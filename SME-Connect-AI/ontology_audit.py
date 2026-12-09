"""Cross-check bounded reasoner against OWL-RL and SPARQL."""
from tempfile import TemporaryDirectory
from pathlib import Path
from owlready2 import World
from rdflib import Graph
from owlrl import DeductiveClosure, OWLRL_Semantics
from knowledge import SOURCE, NS, Knowledge

def audit():
    with TemporaryDirectory() as tmp:
        world=World()
        onto=world.get_ontology(SOURCE.as_uri()).load()
        path=Path(tmp)/"converted.rdf"
        onto.save(file=str(path),format="rdfxml")
        g=Graph().parse(path,format="xml")
        before=len(g)
        DeductiveClosure(OWLRL_Semantics).expand(g)
        kb=Knowledge()
        for category,cls in [("finance","FinancialSupportProgram"),("training","TrainingSupportProgram")]:
            rows=g.query("SELECT ?s WHERE { ?s a <"+NS+cls+"> }")
            if {str(row.s) for row in rows}!={r["source"] for r in kb.find(category)}:
                raise RuntimeError("Symbolic reasoner disagreement")
        return {"before":before,"after":len(g),"cross_check":"passed"}
if __name__=="__main__":print(audit())
