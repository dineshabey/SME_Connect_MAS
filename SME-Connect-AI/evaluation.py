"""Small deterministic regression benchmark; not an estimate of population accuracy."""
from advisor import run_custom, build_graph
from time import perf_counter
import json
CASES=[
 ("loan",{"RegionalEnterpriseDevelopmentProgram"}),
 ("training",{"BrainIntoBusiness"}),
 ("finance and training",{"RegionalEnterpriseDevelopmentProgram","BrainIntoBusiness"}),
 ("market",set()),
 ("ණය සහ පුහුණු",{"RegionalEnterpriseDevelopmentProgram","BrainIntoBusiness"}),
]
def evaluate():
    graph=build_graph()
    results=[]
    for q,expected in CASES:
        start=perf_counter()
        s=graph.invoke({"question":q,"evidence":[],"trace":[]},{"recursion_limit":10})
        actual={r["id"] for r in s["report"]["matches"]}
        results.append({"question":q,"expected":sorted(expected),"actual":sorted(actual),"passed":actual==expected,"seconds":round(perf_counter()-start,4)})
    return {"cases":results,"pass_rate":sum(r["passed"] for r in results)/len(results)}
if __name__=="__main__":
    report=evaluate()
    print(json.dumps(report,indent=2,ensure_ascii=False))
    if report["pass_rate"]!=1: raise SystemExit(1)
