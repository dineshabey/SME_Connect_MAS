"""Read-only OWL/XML knowledge adapter. Never loads arbitrary user files."""
from pathlib import Path
from defusedxml import ElementTree as ET
from collections import defaultdict
import hashlib

SOURCE = Path(__file__).parent / "data" / "sme.owl"
NS = "http://www.semanticweb.org/srilanka/sme-support#"

def tag(e):
    return e.tag.rsplit("}", 1)[-1]

def iri(e):
    return e.attrib["IRI"].removeprefix("#")

class Knowledge:
    """Bounded, explicit forward chaining for the ontology's supported axioms."""
    def __init__(self):
        raw = SOURCE.read_bytes()
        if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
            raise ValueError("Unsafe XML")
        self.version = hashlib.sha256(raw).hexdigest()
        root = ET.fromstring(raw)
        self.types = defaultdict(set)
        self.edges = set()
        self.names = {}
        self.proofs = {}
        self.subclasses = []
        self.inverses = []
        self.rules = []
        for ax in root:
            children = list(ax)
            kind = tag(ax)
            if kind == "ClassAssertion" and len(children)==2:
                self.add_type(iri(children[1]), iri(children[0]), "asserted")
            elif kind == "ObjectPropertyAssertion":
                p,s,o = map(iri,children)
                self.edges.add((s,p,o))
            elif kind == "DataPropertyAssertion":
                p,s = map(iri,children[:2])
                if p=="programName":
                    self.names[s]=children[2].text
            elif kind=="SubClassOf" and all(tag(c)=="Class" for c in children):
                self.subclasses.append(tuple(map(iri,children)))
            elif kind=="InverseObjectProperties":
                self.inverses.append(tuple(map(iri,children)))
            elif kind=="EquivalentClasses":
                a,b=children
                if tag(a)=="Class" and tag(b)=="ObjectIntersectionOf":
                    base,restriction=list(b)
                    if tag(base)=="Class" and tag(restriction)=="ObjectSomeValuesFrom":
                        p,c=list(restriction)
                        self.rules.append((iri(a),iri(base),iri(p),iri(c)))
        self.close()

    def add_type(self, s,t,proof):
        if t not in self.types[s]:
            self.types[s].add(t)
            self.proofs[s,t]=proof
            return True
        return False

    def close(self):
        changed=True
        while changed:
            changed=False
            for s,p,o in list(self.edges):
                for a,b in self.inverses:
                    inverse=b if p==a else a if p==b else None
                    if inverse and (o,inverse,s) not in self.edges:
                        self.edges.add((o,inverse,s)); changed=True
            for s,types in list(self.types.items()):
                for a,b in self.subclasses:
                    if a in types:
                        changed |= self.add_type(s,b,f"subclass:{a}")
                for target,base,prop,filler in self.rules:
                    if base in types:
                        for subject,p,obj in sorted(self.edges):
                            if subject==s and p==prop and filler in self.types.get(obj,set()):
                                changed |= self.add_type(s,target,f"{base} AND {prop}({obj}) AND {filler}({obj})")
    def find(self, category):
        allowed={"finance":"FinancialSupportProgram","training":"TrainingSupportProgram","market":"MarketSupportProgram"}
        target=allowed[category]
        return [{"id":s,"name":self.names.get(s,s),"category":category,
                 "evidence":self.proofs[s,target],"source":NS+s,"ontology_sha256":self.version,
                 "eligibility":"unknown","availability":"unknown"}
                for s in sorted(self.types) if target in self.types[s]]
