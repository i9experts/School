"""Brevo School network model: calculation engine (mirrors the Excel workbook's formulas).

Each campus follows the Faisalabad campus plan (feasibility/model/model_results.json), adjusted by
city factors for fees, rent, salaries, fit-out and enrolment, shifted to its opening year and
re-priced for the year it opens. The group adds a central office and pays tax on combined profit.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FSD = json.load(open(ROOT / "model" / "model_results.json"))

YEARS = [f"{2027 + c}-{str(2028 + c)[-2:]}" for c in range(15)]   # 2027-28 .. 2041-42
N = len(YEARS)
T = 15   # campus years 0 (pre-opening) .. 14

# ---- inputs -------------------------------------------------------------------------------
GEN = dict(
    template_fee_inc=0.07,   # annual fee increase built into the Faisalabad plan
    fee_inc=0.05,            # annual fee increase allowed for existing students (all 3 provinces: 5%)
    new_fee_infl=0.07,       # rise in opening fee levels for a campus that opens later
    cost_infl=0.08,          # rise in cost levels for a campus that opens later
    tpl_sal_inc=0.08, sal_inc=0.06,      # yearly salary increase: Faisalabad plan vs network plan
    tpl_rent_inc=0.10, rent_inc=0.07,    # yearly rent escalation: Faisalabad plan vs network plan
    tpl_other_inc=0.08, other_inc=0.06,  # yearly rise in other running costs
    tax=0.29,
    owner=100e6,             # owner's money already committed (Faisalabad)
    co_start=2,              # central office starts 2029-30 (Lahore's pre-opening year)
    co_fixed=25e6,           # central office fixed cost in its first year
    co_per_campus=5e6,       # extra central office cost per campus open or preparing
    co_setup=15e6,           # one-off: school management system, finance system, academy fit-out
    co_growth=0.08,
)
CITIES = [
    # key, name, province, first teaching year index, factors vs Faisalabad
    dict(key="fsd", name="Faisalabad", prov="Punjab", open=1, fee=1.00, rent=1.00, sal=1.00, capex=1.00, enr=1.00, mkt=1.00, ops=1.00),
    dict(key="lhr", name="Lahore", prov="Punjab", open=3, fee=1.20, rent=1.60, sal=1.15, capex=1.10, enr=1.00, mkt=1.30, ops=1.10),
    dict(key="khi", name="Karachi", prov="Sindh", open=4, fee=1.20, rent=1.70, sal=1.20, capex=1.15, enr=1.00, mkt=1.30, ops=1.15),
    dict(key="isb", name="Islamabad", prov="Islamabad Capital Territory", open=5, fee=1.30, rent=1.80, sal=1.20, capex=1.15, enr=0.90, mkt=1.20, ops=1.10),
]

# template rows: (key, Faisalabad row name, which factor, growth used to extend years 11-14, kind)
ROWS = [
    ("students", "Total students", "enr", 0.0, "count"),
    ("tuition", "Tuition fees (after discounts and collection)", "fee*enr", "fee", "rev"),
    ("admission", "Admission fees", "fee*enr", "fee", "rev"),
    ("annual", "Annual charges", "fee*enr", "fee", "rev"),
    ("other_inc", "Other income (uniform and books margin)", "fee*enr", "fee", "rev"),
    ("teachers", "Teacher salaries and benefits", "sal*enr", 0.08, "cost"),
    ("support", "Leadership and support staff", "sal", 0.08, "cost"),
    ("rent", "Building rent", "rent", 0.10, "cost"),
    ("utilities", "Utilities", "ops", 0.08, "cost"),
    ("marketing", "Marketing", "mkt", 0.08, "cost"),
    ("materials", "Teaching materials and consumables", "enr", 0.08, "cost"),
    ("tarbiyah", "Tarbiyah programmes, events and trips", "enr", 0.08, "cost"),
    ("it_admin", "IT, insurance, maintenance and administration", "ops", 0.08, "cost"),
    ("training", "Teacher training and Cambridge membership", "sal", 0.08, "cost"),
    ("preopen", "Registration, legal and recruitment (pre-opening)", "ops", 0.0, "cost"),
    ("capex", "Capital investment", "capex", 0.08, "capex"),
    ("depr", "Depreciation", "capex", 0.08, "capex"),
    ("deposit", "Rent security deposit (refundable)", "rent", 0.0, "capex"),
]
REV = [r[0] for r in ROWS if r[4] == "rev"]
PAY = ("teachers", "support", "training")
COST = [r[0] for r in ROWS if r[4] == "cost"]


def template(scen):
    """Faisalabad campus plan by campus year 0..14 (years 11-14 extended at each row's growth rate)."""
    rows = FSD["rows"][scen]
    out = {}
    for key, name, _, g, _ in ROWS:
        v = [x or 0 for x in rows[name]]
        g = GEN["template_fee_inc"] if g == "fee" else g
        while len(v) < T:
            v.append(0 if key in ("preopen", "deposit") else v[-1] * (1 + g))
        out[key] = v
    return out


def campus(city, scen, gen=GEN, open_override=None):
    tp = template(scen)
    op = city["open"] if open_override is None else open_override
    k = op - 1                      # years later than Faisalabad
    res = {key: [0.0] * N for key, *_ in ROWS}
    for c in range(N):
        t = c - k
        if t < 0 or t >= T:
            continue
        for key, _, fac, _, kind in ROWS:
            f = 1.0
            for part in fac.split("*"):
                f *= city[part]
            if kind == "rev":
                f *= (1 + gen["new_fee_infl"]) ** k
                if t >= 2:
                    f *= ((1 + gen["fee_inc"]) / (1 + gen["template_fee_inc"])) ** (t - 1)
            elif kind in ("cost", "capex"):
                f *= (1 + gen["cost_infl"]) ** k
                if kind == "cost" and t >= 2 and key != "preopen":
                    grp = "sal" if key in PAY else "rent" if key == "rent" else "other"
                    f *= ((1 + gen[grp + "_inc"]) / (1 + gen["tpl_" + grp + "_inc"])) ** (t - 1)
            res[key][c] = tp[key][t] * f
    res["revenue"] = [sum(res[r][c] for r in REV) for c in range(N)]
    res["opex"] = [sum(res[r][c] for r in COST) for c in range(N)]
    res["ebitda"] = [res["revenue"][c] - res["opex"][c] for c in range(N)]
    res["campus_cf"] = [res["ebitda"][c] - res["capex"][c] - res["deposit"][c] for c in range(N)]
    return res


def central(campuses, gen=GEN):
    co, setup = [0.0] * N, [0.0] * N
    for c in range(gen["co_start"], N):
        active = sum(1 for r in campuses if r["revenue"][c] > 0 or r["opex"][c] > 0)
        co[c] = (gen["co_fixed"] + gen["co_per_campus"] * active) * (1 + gen["co_growth"]) ** (c - gen["co_start"])
    setup[gen["co_start"]] = gen["co_setup"]
    return co, setup


def group(scen="base", gen=GEN, cities=CITIES, opens=None):
    cs = [campus(ct, scen, gen, None if opens is None else opens[i]) for i, ct in enumerate(cities)]
    co, setup = central(cs, gen)
    g = {k: [sum(r[k][c] for r in cs) for c in range(N)] for k in ["students", "revenue", "opex", "ebitda", "capex", "depr", "deposit"]}
    g["central"] = co
    g["central_setup"] = setup
    g["ebitda"] = [g["ebitda"][c] - co[c] for c in range(N)]
    g["depr"] = [g["depr"][c] + (setup[gen["co_start"]] / 5 if gen["co_start"] < c <= gen["co_start"] + 5 else 0) for c in range(N)]
    g["pbt"] = [g["ebitda"][c] - g["depr"][c] for c in range(N)]
    loss, tax = 0.0, []
    for c in range(N):
        p = g["pbt"][c]
        if p < 0:
            loss += -p
            tax.append(0.0)
        else:
            used = min(loss, p)
            loss -= used
            tax.append((p - used) * gen["tax"])
    g["tax"] = tax
    g["net"] = [g["pbt"][c] - tax[c] for c in range(N)]
    g["fcf"] = [g["ebitda"][c] - tax[c] - g["capex"][c] - g["deposit"][c] - setup[c] for c in range(N)]
    cum, s = [], 0.0
    for x in g["fcf"]:
        s += x
        cum.append(s)
    g["cum"] = cum
    return cs, g


def kpis(cs, g, gen=GEN, cities=CITIES):
    peak = -min(g["cum"])
    trough = g["cum"].index(min(g["cum"]))
    pay = next((YEARS[c] for c in range(trough, N) if g["cum"][c] >= 0), "after 2041-42")
    first_np = next((YEARS[c] for c in range(N) if g["net"][c] > 0 and all(g["net"][x] > 0 for x in range(c, N))), "none")
    per = []
    for ct, r in zip(cities, cs):
        k = ct["open"] - 1
        cum, s = [], 0.0
        for x in r["campus_cf"]:
            s += x
            cum.append(s)
        y5 = k + 5
        per.append(dict(
            name=ct["name"], opens=YEARS[ct["open"]],
            peak=-min(cum),
            y1_students=r["students"][k + 1], y5_students=r["students"][y5] if y5 < N else None,
            y5_rev=r["revenue"][y5] if y5 < N else None,
            y5_margin=(r["ebitda"][y5] / r["revenue"][y5]) if y5 < N else None,
            first_ebitda=next((YEARS[c] for c in range(k + 1, N) if r["ebitda"][c] > 0), "none"),
            payback=next((YEARS[c] for c in range(k + 1, N) if cum[c] >= 0), "after 2041-42"),
            y1_fee_month=None,
        ))
    return dict(peak=peak, trough_year=YEARS[trough], investor_need=max(0, peak - gen["owner"]),
                payback=pay, first_net_profit=first_np, per_campus=per,
                rev_final=g["revenue"][-1], ebitda_final=g["ebitda"][-1], students_final=g["students"][-1],
                net_final=g["net"][-1])


if __name__ == "__main__":
    for s in ["worst", "base", "best"]:
        cs, g = group(s)
        k = kpis(cs, g)
        print(s, round(k["peak"] / 1e6), k["trough_year"], k["payback"], k["first_net_profit"], round(k["rev_final"] / 1e6), round(k["students_final"]))
        for p in k["per_campus"]:
            print("   ", p["name"], round(p["peak"] / 1e6), p["first_ebitda"], p["payback"], p["y5_rev"] and round(p["y5_rev"] / 1e6), p["y5_margin"] and round(p["y5_margin"], 3))
    old = dict(GEN, sal_inc=0.08, rent_inc=0.10, other_inc=0.08)
    cs, g = group("base", old); k = kpis(cs, g, old); print("base, Faisalabad cost growth", round(k["peak"] / 1e6), k["payback"])
    g7 = dict(GEN, fee_inc=0.07)
    cs, g = group("base", g7); k = kpis(cs, g, g7); print("base fee7", round(k["peak"] / 1e6), k["payback"])
    cs, g = group("base", opens=[1, 1, 1, 1]); k = kpis(cs, g); print("all at once", round(k["peak"] / 1e6), k["trough_year"], k["payback"])
    f1 = [CITIES[0]]
    for lab, gg in [("FSD orig 7% fees, orig costs", dict(GEN, fee_inc=0.07, sal_inc=0.08, rent_inc=0.10, other_inc=0.08, co_fixed=0, co_per_campus=0, co_setup=0)),
                    ("FSD 5% fees, orig costs", dict(GEN, sal_inc=0.08, rent_inc=0.10, other_inc=0.08, co_fixed=0, co_per_campus=0, co_setup=0)),
                    ("FSD 5% fees, network costs", dict(GEN, co_fixed=0, co_per_campus=0, co_setup=0))]:
        cs, g = group("base", gg, f1); k = kpis(cs, g, gg, f1); print(lab, round(k["peak"] / 1e6), k["payback"], round(g["ebitda"][10]/g["revenue"][10],3))


def value_view(g, multiple=6.0):
    """Indicative equity value in 2041-42: EBITDA multiple plus cumulative cash (negative = funding still owed)."""
    return multiple * g["ebitda"][-1] + g["cum"][-1]


def scenario(label, gen=GEN, cities=CITIES, scen="base", opens=None):
    cs, g = group(scen, gen, cities, opens)
    k = kpis(cs, g, gen, cities)
    return dict(label=label, peak=k["peak"], investor=k["investor_need"], trough=k["trough_year"], payback=k["payback"],
                ebitda_final=g["ebitda"][-1], margin_final=g["ebitda"][-1] / g["revenue"][-1],
                value=value_view(g), multiple=value_view(g) / k["peak"])


def big(fn):
    return [ct if ct["key"] == "fsd" else fn(dict(ct)) for ct in CITIES]


def levers():
    out = [scenario("Base plan")]
    out.append(scenario("Rent escalation 5% a year (10% every two years)", dict(GEN, rent_inc=0.05)))
    out.append(scenario("Salary increases 5% instead of 6%", dict(GEN, sal_inc=0.05)))
    out.append(scenario("Fees 10% higher in the three big cities", cities=big(lambda c: dict(c, fee=c["fee"] * 1.10))))
    out.append(scenario("Rent 20% lower in the big cities (smaller plot, longer lease)", cities=big(lambda c: dict(c, rent=c["rent"] * 0.8))))
    out.append(scenario("Fee increases of 7% approved by the regulator", dict(GEN, fee_inc=0.07)))
    out.append(scenario("Three campuses only (no Islamabad)", cities=CITIES[:3]))
    return out


TARGET_GEN = dict(GEN, rent_inc=0.05)
TARGET_CITIES = big(lambda c: dict(c, fee=c["fee"] * 1.10, rent=c["rent"] * 0.9))
