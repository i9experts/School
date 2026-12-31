"""Write network_results.json (all figures the report and deck use) from engine.py."""
import json
from pathlib import Path
import engine as E

def run(gen, cities, scen="base", opens=None):
    cs, g = E.group(scen, gen, cities, opens)
    k = E.kpis(cs, g, gen, cities)
    return cs, g, k

out = {"years": E.YEARS, "cities": E.CITIES, "gen": E.GEN}
for lab, gen, cities in [("base", E.GEN, E.CITIES), ("target", E.TARGET_GEN, E.TARGET_CITIES)]:
    out[lab] = {}
    for s in ["worst", "base", "best"]:
        cs, g, k = run(gen, cities, s)
        out[lab][s] = dict(group={kk: v for kk, v in g.items()}, kpi=k,
                           campuses=[{kk: r[kk] for kk in ["students", "revenue", "ebitda", "campus_cf", "capex"]} for r in cs],
                           value=E.value_view(g))
out["target_cities"] = E.TARGET_CITIES
out["levers"] = E.levers() + [E.scenario("Target plan (fees +10%, rent -10%, 5% rent escalation)", E.TARGET_GEN, E.TARGET_CITIES)]
out["all_at_once"] = {s: E.scenario("All four open in 2028-29", scen=s, opens=[1, 1, 1, 1]) for s in ["worst", "base", "best"]}
f1 = [E.CITIES[0]]
noco = dict(co_fixed=0, co_per_campus=0, co_setup=0)
fs = []
for lab, gg in [("Faisalabad study as approved: 7% fee increases, 8% salaries, 10% rent", dict(E.GEN, fee_inc=0.07, sal_inc=0.08, rent_inc=0.10, other_inc=0.08, **noco)),
                ("Fees capped at 5%, costs as in the approved study", dict(E.GEN, sal_inc=0.08, rent_inc=0.10, other_inc=0.08, **noco)),
                ("Fees capped at 5%, salaries 6%, rent 7%, other costs 6%", dict(E.GEN, **noco))]:
    cs, g, k = run(gg, f1)
    fs.append(dict(label=lab, peak=k["peak"], payback=k["payback"], margin_y10=g["ebitda"][10] / g["revenue"][10], ebitda_y10=g["ebitda"][10]))
out["faisalabad_cap"] = fs
Path(__file__).with_name("network_results.json").write_text(json.dumps(out, indent=1, default=float))
print("ok")
