#!/usr/bin/env python3
"""Build the Brevo network expansion study (HTML; PDF via ../render_pdf.js)."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRAND = HERE.parents[1] / "brand"
D = json.load(open(HERE / "network_results.json"))
Y = D["years"]
src = (HERE.parent / "build_report.py").read_text()
CSS = src[src.index("<style>") + 7: src.index("@media print")].replace("{{", "{").replace("}}", "}")
PRINT = src[src.index("@media print"): src.index("</style>")].replace("{{", "{").replace("}}", "}")
hlogo = re.sub(r'width="\d+(\.\d+)?" height="\d+"', 'class="hlogo"', (BRAND / "logo/brevo-logo-horizontal-reverse.svg").read_text(), count=1)

cr = lambda v: f"{v / 1e7:,.1f}"                    # PKR crore
crr = lambda v: f"{v / 1e7:,.0f}"
pct = lambda v: f"{v * 100:.0f}%"
B, T = D["base"], D["target"]
tb, tbest, twor = T["base"], T["best"], T["worst"]
kb = tb["kpi"]
cities = D["cities"]
tcities = D["target_cities"]

# ---------------- chart: cumulative group cash, four lines
def line_chart(series, h=300, lo=-250, hi=200, step=50, label=""):
    W, PL, PB, PT = 760, 54, 34, 14
    n = len(Y)
    xs = lambda i: PL + i * (W - PL - 10) / (n - 1)
    yc = lambda v: PT + (hi - v) / (hi - lo) * (h - PT - PB)
    grid = "".join(f'<line x1="{PL}" x2="{W - 6}" y1="{yc(v):.1f}" y2="{yc(v):.1f}" class="gr{" zero" if v == 0 else ""}"/><text x="{PL - 8}" y="{yc(v) + 4:.1f}" text-anchor="end" class="ax">{v}</text>' for v in range(lo, hi + 1, step))
    xl = "".join(f'<text x="{xs(i):.1f}" y="{h - 12}" text-anchor="middle" class="ax">{Y[i][:4]}</text>' for i in range(0, n, 2))
    lines = ""
    for name, vals, col, dash in series:
        pts = " ".join(f"{xs(i):.1f},{yc(max(lo, min(hi, v / 1e7))):.1f}" for i, v in enumerate(vals))
        lines += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" {"stroke-dasharray=\"6 5\"" if dash else ""}/>'
        lines += f'<text x="{W - 8}" y="{yc(max(lo, min(hi, vals[-1] / 1e7))) - 6:.1f}" text-anchor="end" class="ax" style="fill:{col};font-weight:600">{name}</text>'
    return f'<svg viewBox="0 0 {W} {h}" class="chart" role="img" aria-label="{label}">{grid}{lines}{xl}</svg>'

chart_cash = line_chart([
    ("Target, best", tbest["group"]["cum"], "var(--pos)", True),
    ("Target plan", tb["group"]["cum"], "var(--claret)", False),
    ("Base estimates", B["base"]["group"]["cum"], "var(--gold)", False),
    ("Target, worst", twor["group"]["cum"], "var(--neg)", True),
], label="Cumulative group cash flow in PKR crore, 2027-28 to 2041-42")

# ---------------- tables
def yt(rows):
    out = ""
    for a, b in ((0, 8), (8, len(Y))):
        h = "".join(f"<th>{y}</th>" for y in Y[a:b])
        body = ""
        for lab, vals, bold, fmt in rows:
            cells = "".join(f'<td class="{"neg" if (v or 0) < 0 else ""}">{fmt(v)}</td>' for v in vals[a:b])
            body += f'<tr class="{"b" if bold else ""}"><td>{lab}</td>{cells}</tr>'
        out += f'<div class="tw"><table class="yt half"><thead><tr><th>PKR crore</th>{h}</tr></thead><tbody>{body}</tbody></table></div>'
    return out

g = tb["group"]
num = lambda v: f"{v:,.0f}"
group_table = yt([
    ("Students", g["students"], False, num),
    ("Revenue", g["revenue"], False, cr),
    ("Central office", [-x for x in g["central"]], False, cr),
    ("Operating profit (EBITDA)", g["ebitda"], True, cr),
    ("Net profit after tax", g["net"], False, cr),
    ("Capital investment and deposits", [-(a + b + c) for a, b, c in zip(g["capex"], g["deposit"], g["central_setup"])], False, cr),
    ("Free cash flow", g["fcf"], True, cr),
    ("Cumulative cash flow", g["cum"], True, cr),
])

# per-campus table
def campus_rows(res, cts):
    out = ""
    for ct, p in zip(cts, res["kpi"]["per_campus"]):
        out += (f"<tr><td>{p['name']}</td><td>{p['opens']}</td><td class='n'>{cr(p['peak'])}</td><td class='n'>{num(p['y5_students'] or 0)}</td>"
                f"<td class='n'>{cr(p['y5_rev'] or 0)}</td><td class='n'>{pct(p['y5_margin'] or 0)}</td><td>{p['first_ebitda']}</td><td>{p['payback']}</td></tr>")
    return out
campus_head = "<tr><th>Campus</th><th>First teaching year</th><th>Own peak cash need<small>PKR crore</small></th><th>Students<small>year 5</small></th><th>Revenue<small>year 5, PKR crore</small></th><th>Operating margin<small>year 5</small></th><th>Covers running costs</th><th>Pays back its own cash</th></tr>"

# city table
fac_rows = [("fee", "Fee level"), ("rent", "Building rent"), ("sal", "Salaries"), ("capex", "Fit-out and equipment"), ("enr", "Enrolment"), ("mkt", "Marketing")]
city_head = "".join(f"<th>{c['name']}</th>" for c in cities)
city_tab = "".join(f"<tr><td>{lab}</td>" + "".join(f"<td class='n'>{c[k]:.2f}×</td>" for c in cities) + "</tr>" for k, lab in fac_rows)
first_fee = lambda c, k=1.0: [round(f * c["fee"] * k * 1.07 ** (c["open"] - 1) / 500) * 500 for f in (19500, 23000, 27500)]
fee_tab = "".join(f"<tr><td>{c['name']} ({Y[c['open']]})</td>" + "".join(f"<td class='n'>{v:,}</td>" for v in first_fee(tc)) + "</tr>" for c, tc in zip(cities, tcities))

# levers as bars (value multiple)
lev = D["levers"]
mx = max(l["multiple"] for l in lev)
lever_bars = "".join(
    f'<div class="bar"><span>{l["label"]}</span><i><b style="width:{max(0, l["multiple"]) / mx * 100:.0f}%"></b></i><em>{l["multiple"]:.1f}×</em><small>pays back {l["payback"]}</small></div>'
    for l in lev)

# Faisalabad cap table
fcap = "".join(f"<tr><td>{f['label']}</td><td class='n'>{cr(f['peak'])}</td><td>{f['payback']}</td><td class='n'>{pct(f['margin_y10'])}</td></tr>" for f in D["faisalabad_cap"])

# funding draws (target, base)
need = [max(0, -x - D["gen"]["owner"]) for x in g["cum"]]
draws = [need[0]] + [max(0, need[i] - need[i - 1]) for i in range(1, len(need))]
draw_rows = "".join(f"<tr><td>{Y[i]}</td><td class='n'>{cr(draws[i])}</td><td class='n'>{cr(need[i])}</td></tr>" for i in range(len(Y)) if draws[i] > 0)

aao = D["all_at_once"]
fsd_worst_peak = D["base"]["worst"]["kpi"]["per_campus"][0]["peak"]

html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brevo network expansion study</title>
<meta name="claude:search" content="A study of opening Brevo School campuses in Lahore, Karachi and Islamabad after Faisalabad: city comparison, opening rules for each campus, a group financial model with cash charts, the levers that make the network investable, funding needed from investors, risks and next steps. A school network expansion plan or multi-campus business case.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Marcellus&family=Outfit:wght@300;400;500;600&display=swap">
<style>{CSS}
.bars{{display:grid;gap:10px;margin:14px 0}}
.bar{{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) 3.2em 9.5em;gap:12px;align-items:center;font-size:14px}}
.bar i{{height:12px;background:var(--chip);border-radius:6px;overflow:hidden}} .bar b{{display:block;height:100%;background:var(--claret)}}
.bar:last-child b{{background:var(--gold)}} .bar em{{font-style:normal;font-weight:600;text-align:right}} .bar small{{color:var(--muted)}}
.yt.half{{min-width:640px}}
.gate{{counter-reset:g;display:grid;gap:8px;padding:0;list-style:none;max-width:none}}
.gate li{{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:12px 16px;display:grid;grid-template-columns:2em minmax(0,1fr);gap:8px}}
.gate li::before{{counter-increment:g;content:counter(g);font-family:var(--display);font-size:24px;color:var(--accent);line-height:1}}
@media (max-width:700px){{.bar{{grid-template-columns:1fr 3em;}} .bar i,.bar small{{grid-column:1/-1}}}}
{PRINT}
</style></head><body>
<header class="cover"><div class="in">
{hlogo}
<div class="meta"><span>Network expansion study</span><span>Lahore · Karachi · Islamabad</span><span>December 2026</span></div>
<h1>Brevo beyond Faisalabad: a four-campus network</h1>
<p>Should Brevo open its own campuses in Lahore, Karachi and Islamabad, when, on what conditions, and how much money from investors would it take? Prepared for the founder, the Board and prospective investors.</p>
</div></header>
<div class="wrap">
<nav><ol>
<li><a href="#s1">Summary</a></li><li><a href="#s2">The 5% fee cap</a></li><li><a href="#s3">The three cities</a></li><li><a href="#s4">Order and opening rules</a></li>
<li><a href="#s5">Group financials</a></li><li><a href="#s6">What makes it investable</a></li><li><a href="#s7">One at a time or all at once</a></li>
<li><a href="#s8">Funding and investors</a></li><li><a href="#s9">Central office</a></li><li><a href="#s10">Brand across cities</a></li><li><a href="#s11">Risks</a></li><li><a href="#s12">Decisions and next steps</a></li>
</ol></nav>
<main>

<section id="s1"><span class="num">01</span><h2>Summary and recommendation</h2>
<div class="verdict">
<p><b>Yes, Brevo can become a four-campus network, but only one campus at a time, and only if each new campus is cheaper to run than today's estimates assume.</b></p>
<p>On today's estimates the network needs about PKR {crr(B['base']['kpi']['peak'])} crore at its low point and has barely paid back by 2041-42. That is not yet a case investors would back.</p>
<p>The <b>target plan</b> fixes this with three conditions: fees about 10% higher in the big cities than first estimated, rent about 10% lower, and leases that rise no more than 5% a year. The network then needs PKR {crr(kb['peak'])} crore at its low point in {kb['trough_year']}, of which about PKR {crr(kb['investor_need'])} crore must come from investors. It pays back in {kb['payback']} and earns a {pct(g['ebitda'][-1] / g['revenue'][-1])} operating margin at full size.</p>
<p><b>Recommendation:</b> open Lahore in 2030, Karachi in 2031 and Islamabad in 2032, each only after the campus before it passes the opening rules in section 4. Start talking to investors in 2029, once Faisalabad's first two admission rounds are known.</p>
</div>
<div class="kpis">
<div class="kpi"><b>{crr(kb['peak'])} cr</b><span>Peak funding need, target plan ({kb['trough_year']})</span></div>
<div class="kpi"><b>{crr(kb['investor_need'])} cr</b><span>From investors, beyond the owner's PKR 10 crore</span></div>
<div class="kpi"><b>{kb['payback']}</b><span>Group pays back its cash</span></div>
<div class="kpi"><b>{num(g['students'][-1])}</b><span>Students across four campuses at full size</span></div>
</div>
<p class="note">PKR crore = 10 million rupees. All figures are nominal (inflated) rupees. City costs and fees are planning estimates to be replaced with local quotes.</p>
</section>

<section id="s2"><span class="num">02</span><h2>The 5% fee cap changes the arithmetic</h2>
<p>All three provinces limit how much a private school can raise fees for existing students each year. Sindh's 5% limit was upheld by the Supreme Court in 2019. In Punjab, the Lahore High Court struck down an 8% rise in 2020 and allowed 5%. In Islamabad, PEIRA (the regulator) allows 5%, and up to 8% only with justification. A new campus can set its own opening fees, but after that its fees can rise only about 5% a year.</p>
<p>The approved Faisalabad study assumed 7% fee rises a year with salaries rising 8% and rent 10%. Under a 5% cap, with costs rising faster than fees, Faisalabad would never pay back. If salary rises are held at 6% and rent escalation at 7%, Faisalabad's result is the same as approved.</p>
<div class="tw"><table><thead><tr><th>Faisalabad campus on its own</th><th>Peak cash need<small>PKR crore</small></th><th>Pays back</th><th>Operating margin<small>year 10</small></th></tr></thead><tbody>{fcap}</tbody></table></div>
<p><b>What this means:</b> every Brevo campus must keep pay rises and rent escalation close to the fee cap. This becomes a standing rule for the Board. The network plan uses 5% fee rises, 6% salary rises, 7% rent escalation (5% in the target plan) and 6% for other costs. The Faisalabad model should be updated to the same rule.</p>
</section>

<section id="s3"><span class="num">03</span><h2>The three cities</h2>
<div class="cards">
<div class="card"><h4>Lahore · second campus, 2030-31</h4><p>The largest premium-school market in Punjab, two hours from Faisalabad, same regulator and paperwork. Toughest competition (Beaconhouse, The City School, Lahore Grammar School, Roots and others), so Brevo must arrive with Faisalabad's results to show. Look at growing family areas such as DHA, Johar Town, Bahria Town and Lake City.</p></div>
<div class="card"><h4>Karachi · third campus, 2031-32</h4><p>Pakistan's biggest city and the founder's home ground: staff, landlords and parent networks are known. Deenway's three Karachi branches mean the Brevo site must sit away from their catchments so the two brands do not compete. Sindh's 5% fee cap is the firmest of the three provinces; registration is with Sindh's Directorate of Inspection and Registration of Private Institutions.</p></div>
<div class="card"><h4>Islamabad · fourth campus, 2032-33</h4><p>Higher family incomes and strong demand for values-led schooling, with established competitors (Beaconhouse, The City School, Roots, Headstart). A smaller city, so the plan assumes 10% fewer students than Faisalabad. Rents are the highest of the four. Look at newer sectors and housing schemes where young families are moving.</p></div>
<div class="card"><h4>Why not Peshawar now</h4><p>The values fit is strong, but fewer families can pay Brevo's fees and transport and security add cost. Keep it as a fifth-campus option once the network is proven.</p></div>
</div>
<h3>City factors used, compared with Faisalabad</h3>
<div class="tw"><table><thead><tr><th>Factor</th>{city_head}</tr></thead><tbody>{city_tab}</tbody></table></div>
<p class="note">Base estimates. The target plan raises big-city fees a further 10% and lowers rent 10%. Replace every factor with a survey of ten comparable schools and three property quotes per city before deciding.</p>
<h3>Indicative first-year monthly tuition, target plan</h3>
<div class="tw"><table><thead><tr><th>Campus (opening year)</th><th>Junior<small>Grades 3-5, PKR</small></th><th>Middle<small>Grades 6-8, PKR</small></th><th>O Level<small>PKR</small></th></tr></thead><tbody>{fee_tab}</tbody></table></div>
</section>

<section id="s4"><span class="num">04</span><h2>Order and opening rules</h2>
<div class="tl">
<div><b>April 2028</b>Faisalabad opens.</div>
<div><b>March 2029</b>Lahore decision, after Faisalabad's second admission round. Sign the Lahore lease only if the rules below are met.</div>
<div><b>April 2030</b>Lahore opens. Karachi decision follows Lahore's first admission round.</div>
<div><b>April 2031</b>Karachi opens.</div>
<div><b>April 2032</b>Islamabad opens, if Lahore and Karachi are on plan.</div>
</div>
<h3>A new campus opens only when all of these are true</h3>
<ol class="gate">
<li><span>The newest campus has at least 90% of its planned students for two admission rounds running (Faisalabad: 270 in year 1, 405 in year 2).</span></li>
<li><span>Fee collection is at least 95%, and fewer than 8% of students leave each year.</span></li>
<li><span>Every open campus covers its running costs by its third year, and the group is on or ahead of the cash plan.</span></li>
<li><span>Parents rate the school at least 85% satisfied in the annual survey, and Cambridge checkpoint results are at or above the benchmark.</span></li>
<li><span>The new campus principal has worked at least a year in an open Brevo campus, and 60% of senior teachers are hired.</span></li>
<li><span>All the money the new campus needs, up to its own lowest cash point, is committed before the lease is signed.</span></li>
<li><span>The lease is at least 10 years, rises no more than 10% every two years, and the deposit is no more than six months' rent.</span></li>
<li><span>The provincial registration and the fee schedule are approved before admissions open.</span></li>
</ol>
</section>

<section id="s5"><span class="num">05</span><h2>Group financials</h2>
<p>Cumulative group cash, PKR crore. The target plan is the base case for every line below. Worst and best use the Faisalabad study's worst and best enrolment and fee levels for every campus.</p>
{chart_cash}
<p class="note">In the worst case the network never recovers. That is why the opening rules matter: in the worst case, the rules stop expansion after Faisalabad, and the most at risk is Faisalabad's own PKR {crr(fsd_worst_peak)} crore.</p>
<h3>Target plan, year by year</h3>
{group_table}
<h3>Each campus, target plan</h3>
<div class="tw"><table><thead>{campus_head}</thead><tbody>{campus_rows(tb, tcities)}</tbody></table></div>
<h3>Each campus, base estimates</h3>
<div class="tw"><table><thead>{campus_head}</thead><tbody>{campus_rows(B['base'], cities)}</tbody></table></div>
</section>

<section id="s6"><span class="num">06</span><h2>What makes it investable</h2>
<p>Indicative value in 2041-42 as a multiple of the peak money put in. Value is six times that year's operating profit, plus or minus the cash position. Each bar changes one thing from the base estimates; the last bar is the target plan.</p>
<div class="bars">{lever_bars}</div>
<p>Three findings stand out. Fees and rent in the big cities move the result far more than anything else, so the fee survey and the property search are the most important work before Lahore. Salary rises above the fee cap slowly destroy the margin. And a fourth campus adds value only if all four run well. With three campuses and base costs, the network does no better than with four.</p>
<p class="note">If regulators approve 7% fee rises (possible in Punjab and Islamabad with justification, not in Sindh), the result improves sharply, but the plan must not depend on it.</p>
</section>

<section id="s7"><span class="num">07</span><h2>One at a time, or all at once?</h2>
<div class="tw"><table><thead><tr><th>Case</th><th>One at a time<small>peak need, PKR crore</small></th><th>All four in 2028<small>peak need, PKR crore</small></th></tr></thead><tbody>
<tr><td>Best</td><td class="n">{crr(D['base']['best']['kpi']['peak'])}</td><td class="n">{crr(aao['best']['peak'])}</td></tr>
<tr><td>Base estimates</td><td class="n">{crr(D['base']['base']['kpi']['peak'])}</td><td class="n">{crr(aao['base']['peak'])}</td></tr>
<tr><td>Worst</td><td class="n">{crr(fsd_worst_peak)}<small> (rules stop after Faisalabad)</small></td><td class="n">{crr(aao['worst']['peak'])}</td></tr>
</tbody></table></div>
<p>On paper, opening all four together needs a little less money in the base case, because the later campuses do not suffer five years of rising prices. But it bets about PKR {crr(aao['worst']['peak'])} crore before a single campus has shown that parents choose Brevo. It also needs four principals, four leadership teams and about 115 teachers hired in the same year. Opening one campus at a time costs a little more, and the most it can lose is about PKR {crr(fsd_worst_peak)} crore.</p>
</section>

<section id="s8"><span class="num">08</span><h2>Funding and investors</h2>
<p>Under the target plan the owner's PKR 10 crore covers Faisalabad's start. After that, new money is needed each year until {kb['trough_year']}:</p>
<div class="tw"><table><thead><tr><th>Year</th><th>New money that year<small>PKR crore</small></th><th>Total from investors so far<small>PKR crore</small></th></tr></thead><tbody>{draw_rows}</tbody></table></div>
<h3>Suggested structure</h3>
<ul>
<li><b>One holding company</b> (for example Brevo Schools (Private) Limited) owns every campus, the brand and the central office. Investors buy shares in the holding company, not in single campuses, so a weaker campus is carried by stronger ones and tax losses offset profits.</li>
<li><b>Raise in rounds tied to the opening rules.</b> First round in 2029 for Lahore and the central office. Second round in 2030-31 for Karachi and Islamabad. Each round is priced on proven results, so the founder gives up less of the company.</li>
<li><b>Shariah-compliant finance for buildings and equipment.</b> Ijarah (leasing) for equipment and diminishing musharaka for fit-out can lower the shares sold, and suit a values-led brand. Discuss with Islamic banks.</li>
<li><b>Investor seats on the Board</b> in proportion to their shares, with the founder keeping the Tarbiyah and values decisions in a reserved-matters clause.</li>
<li><b>Who to approach:</b> Pakistani family offices and business families, overseas Pakistanis, education and impact investors, and later development finance institutions once three campuses are running.</li>
</ul>
<p>Indicative value in 2041-42 under the target plan is about PKR {crr(tb['value'])} crore, about {tb['value'] / kb['peak']:.1f} times the peak money put in. This is a planning signal, not a valuation; investors will judge it on Faisalabad's real results.</p>
</section>

<section id="s9"><span class="num">09</span><h2>Central office</h2>
<p>A network needs a small team that keeps every campus the same: curriculum and Tarbiyah programme, teacher academy and recruitment, admissions and brand, finance and fees, quality inspections, and IT and the school management system. The plan starts it in 2029-30, a year before Lahore opens, at PKR 2.5 crore a year plus PKR 0.5 crore for each campus, rising 8% a year, with a PKR 1.5 crore one-off for systems and the academy. It costs about 5% of group revenue at full size.</p>
<p>The Faisalabad campus becomes the training campus: every new principal and senior teacher spends time there before their campus opens.</p>
</section>

<section id="s10"><span class="num">10</span><h2>The brand across cities</h2>
<ul>
<li>The crest stays the same everywhere. Faisalabad's Ghanta Ghar becomes the founding campus story, the way a university keeps its founding building in its crest.</li>
<li>The line under the wordmark changes by campus: SCHOOL · LAHORE, SCHOOL · KARACHI, SCHOOL · ISLAMABAD.</li>
<li>Uniform, stationery, signage and social templates carry over unchanged, so set-up costs fall with each campus.</li>
<li>In Karachi, keep Brevo fully separate from Deenway: separate site, staff, social accounts and admissions team.</li>
<li>Trademark: the one national filing at IPO Pakistan covers every city. Check the conflict risk with the existing Brevo email-marketing brand before the network grows.</li>
</ul>
</section>

<section id="s11"><span class="num">11</span><h2>Risks</h2>
<div class="tw"><table class="risk"><thead><tr><th>Risk</th><th>Level</th><th>Response</th></tr></thead><tbody>
<tr><td>Faisalabad fills slower than planned</td><td><span class="pill h">High</span></td><td>The opening rules stop expansion. No lease is signed elsewhere until two good admission rounds.</td></tr>
<tr><td>Costs rise faster than the 5% fee cap</td><td><span class="pill h">High</span></td><td>Board rule: pay rises close to the fee cap. Leases rise no more than 10% every two years. Review each year.</td></tr>
<tr><td>Big-city rents and fees differ from estimates</td><td><span class="pill h">High</span></td><td>Fee survey and three property quotes per city before any decision; rerun the model.</td></tr>
<tr><td>Not enough good principals and teachers</td><td><span class="pill mid">Medium</span></td><td>Teacher academy at Faisalabad; recruit the next principal a year early.</td></tr>
<tr><td>Investors slower to commit than planned</td><td><span class="pill mid">Medium</span></td><td>Each campus's money is committed before its lease; Islamic finance for fit-out; delay a campus rather than open under-funded.</td></tr>
<tr><td>Quality and values drift as the network grows</td><td><span class="pill mid">Medium</span></td><td>Central quality inspections, one Tarbiyah programme, parent surveys; values decisions reserved for the founder and Board.</td></tr>
<tr><td>Rules change in one province</td><td><span class="pill l">Low</span></td><td>Legal review in each province before entry; the holding company spreads the risk.</td></tr>
</tbody></table></div>
</section>

<section id="s12"><span class="num">12</span><h2>Decisions and next steps</h2>
<h3>Decisions for the founder and Board</h3>
<ol class="l">
<li>Adopt the opening rules in section 4 as Board policy.</li>
<li>Adopt the cost rule: pay rises and rent escalation close to the 5% fee cap, and update the Faisalabad model to match.</li>
<li>Approve the order Lahore, Karachi, Islamabad, with Peshawar as a later option.</li>
<li>Approve setting up the holding company before the first investor round.</li>
</ol>
<h3>Work for 2027-2029</h3>
<ol class="l">
<li>Lawyer's opinion on fee rules in Punjab, Sindh and Islamabad, including how opening fees for new classes are set.</li>
<li>Fee survey of ten comparable schools in each of Lahore, Karachi and Islamabad.</li>
<li>Property search: three quotes per city, with the lease terms in rule 7.</li>
<li>Investor list and a short teaser once Faisalabad's first admission round closes.</li>
<li>Talk to two Islamic banks about fit-out finance.</li>
</ol>
</section>

<section><p class="src">Sources for the fee rules: Supreme Court on Sindh's 5% limit (<a href="https://www.dawn.com/news/1487774">Dawn, June 2019</a>); Lahore High Court on Punjab's 8% rise (<a href="https://dawn.com/news/1535283">Dawn, 2020</a>); PEIRA limits in Islamabad (<a href="https://www.dawn.com/news/1967362">Dawn, January 2026</a>, <a href="https://propakistani.pk/2026/01/17/annual-fee-increase-limit-set-for-private-schools/">ProPakistani, January 2026</a>). Rules change; confirm with a lawyer. The financial model is in Brevo_Network_Financial_Model.xlsx.</p></section>
</main></div>
</body></html>'''
(HERE / "brevo-network-expansion-study.html").write_text(html)
print("wrote", len(html))
