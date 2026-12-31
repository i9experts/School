#!/usr/bin/env python3
"""Build the Brevo School network financial model (formula-driven Excel workbook).

Output: feasibility/network/Brevo_Network_Financial_Model.xlsx
Then recalculate cached values with the xlsx skill's scripts/recalc.py.
The workbook mirrors engine.py; the build checks the two agree for the base case.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Side, Border
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

import engine as E

OUT = Path(__file__).resolve().parent / "Brevo_Network_Financial_Model.xlsx"
F = "Arial"
BLUE, BLACK, GREEN = Font(name=F, color="0000FF"), Font(name=F, color="000000"), Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14, color="6E1F2F")
HEAD = Font(name=F, bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor="6E1F2F")
SECT_FILL = PatternFill("solid", fgColor="F3ECE4")
KEY_FILL = PatternFill("solid", fgColor="FFFF00")
TOP = Border(top=Side(style="thin", color="C9A962"))
PKR, PCT, NUM, X2 = '#,##0;(#,##0);"-"', '0.0%;(0.0%);"-"', '#,##0;(#,##0);"-"', '0.00'
COLS = [get_column_letter(3 + i) for i in range(E.N)]        # C..Q
LASTC = COLS[-1]

wb = Workbook()


def sheet(name, widths):
    ws = wb.create_sheet(name) if wb.active.title != "Sheet" else wb.active
    ws.title = name
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.sheet_view.showGridLines = False
    return ws


def head(ws, row, labels, first="", unit=""):
    vals = [first, unit] + labels
    for i, v in enumerate(vals, start=1):
        c = ws.cell(row=row, column=i, value=v)
        c.font, c.fill = HEAD, HEAD_FILL
        c.alignment = Alignment(horizontal="center" if i > 2 else "left", wrap_text=True)
    ws.row_dimensions[row].height = 30


# ------------------------------------------------------------------ Read Me
rm = sheet("Read Me", {"A": 3, "B": 112})
lines = [
    ("Brevo School network: financial model for four campuses", TITLE),
    ("Prepared December 2026 for the founder, the Board and prospective investors. All money in Pakistani rupees (PKR). Academic year runs April to March.", BLACK),
    ("", BLACK),
    ("What it shows", BOLD),
    ("Faisalabad (opens April 2028), Lahore (2030), Karachi (2031) and Islamabad (2032), all owned and run by Brevo, plus a central office, combined into one group with one tax bill.", BLACK),
    ("Each campus follows the approved Faisalabad campus plan (Template sheet), adjusted by city factors on the Assumptions sheet and moved to its opening year.", BLACK),
    ("", BLACK),
    ("How to use", BOLD),
    ("1. Change any blue number on Assumptions. Everything recalculates.", BLACK),
    ("2. Cell C5 on Assumptions picks the scenario: 1 = Worst, 2 = Base, 3 = Best. Worst/Best use the Faisalabad model's worst/best campus plans for every campus.", BLACK),
    ("3. To move a campus, change its first teaching year on Assumptions (row 'First teaching year, index').", BLACK),
    ("", BLACK),
    ("Colour legend", BOLD),
    ("Blue = input. Black = formula. Green = value carried from the Faisalabad model (feasibility/Brevo_Faisalabad_Financial_Model.xlsx). Yellow fill = key assumption.", BLACK),
    ("", BLACK),
    ("Key rule found in this study", BOLD),
    ("Annual fee increases for existing students are capped at about 5% in Punjab, Sindh and Islamabad (court rulings and regulator directions). The network plan therefore uses 5% fee increases, and holds salary increases to 6% and rent escalation to 7% so that costs do not outgrow fees.", BLACK),
    ("", BLACK),
    ("Limits", BOLD),
    ("City factors (fees, rent, salaries, fit-out) are planning estimates, not quotes. Replace them with local quotes and a fee survey before committing to any city.", BLACK),
    ("Years after Faisalabad's tenth year are extended at each line's growth rate; treat 2038-42 figures as indicative.", BLACK),
    ("Tax is a simple 29% on group profit with losses carried forward. Confirm the legal structure and tax with an adviser.", BLACK),
]
for i, (t, f) in enumerate(lines, start=2):
    c = rm.cell(row=i, column=2, value=t)
    c.font, c.alignment = f, Alignment(wrap_text=True, vertical="top")

# ------------------------------------------------------------------ Assumptions
A = {}
asm = sheet("Assumptions", {"A": 3, "B": 56, "C": 15, "D": 15, "E": 15, "F": 15, "G": 64})
asm["B2"], asm["B2"].font = "Assumptions (all inputs)", TITLE
asm["B4"], asm["B4"].font = "Scenario", BOLD
asm["B5"] = "Scenario shown (1 Worst, 2 Base, 3 Best)"
c = asm["C5"]
c.value, c.font, c.fill = 2, BLUE, KEY_FILL
asm["D5"] = '=CHOOSE(C5,"Worst","Base","Best")'
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="3")
asm.add_data_validation(dv)
dv.add("C5")
A["sel"] = "Assumptions!$C$5"

gen_rows = [
    ("template_fee_inc", "Annual fee increase built into the Faisalabad plan", PCT, "As in the approved Faisalabad model."),
    ("fee_inc", "Annual fee increase used in the network plan", PCT, "Cap of about 5% in Punjab (LHC 2020), Sindh (Supreme Court 2019) and Islamabad (PEIRA). Up to 8% only with regulator approval."),
    ("new_fee_infl", "Rise in opening fee levels per year a campus opens later", PCT, "A new campus sets its own first-year fees; assumed to track the market at 7% a year."),
    ("cost_infl", "Rise in cost levels per year a campus opens later", PCT, ""),
    ("tpl_sal_inc", "Salary increase built into the Faisalabad plan", PCT, ""),
    ("sal_inc", "Salary increase used in the network plan", PCT, "Held near the fee cap; review each year with the Board."),
    ("tpl_rent_inc", "Rent escalation built into the Faisalabad plan", PCT, ""),
    ("rent_inc", "Rent escalation used in the network plan", PCT, "Negotiate 10% every two years, or about 7% a year, in every lease."),
    ("tpl_other_inc", "Other running-cost increase built into the Faisalabad plan", PCT, ""),
    ("other_inc", "Other running-cost increase used in the network plan", PCT, ""),
    ("tax", "Corporate tax rate on group profit", PCT, "Simplified; losses carried forward."),
    ("owner", "Owner's money already committed (Faisalabad)", PKR, "From the Faisalabad study."),
    ("co_start", "Central office starts (year index; 2 = 2029-30)", NUM, "One year before Lahore opens."),
    ("co_fixed", "Central office fixed cost in its first year", PKR, "Director of Education, finance, HR and recruitment, admissions and brand, quality and Tarbiyah lead, IT, small office."),
    ("co_per_campus", "Extra central office cost per campus open or preparing", PKR, ""),
    ("co_setup", "Central office one-off set-up (systems and teacher academy)", PKR, "Depreciated over 5 years."),
    ("co_growth", "Central office cost increase per year", PCT, ""),
]
asm["B7"], asm["B7"].font = "General", BOLD
r = 8
for key, label, fmt, note in gen_rows:
    asm.cell(row=r, column=2, value=label)
    c = asm.cell(row=r, column=3, value=E.GEN[key])
    c.font, c.number_format = BLUE, fmt
    if key in ("fee_inc", "sal_inc", "rent_inc"):
        c.fill = KEY_FILL
    asm.cell(row=r, column=7, value=note).alignment = Alignment(wrap_text=True)
    A[key] = f"Assumptions!$C${r}"
    r += 1

r += 1
asm.cell(row=r, column=2, value="Cities (factors compared with Faisalabad)").font = BOLD
r += 1
for j, ct in enumerate(E.CITIES):
    c = asm.cell(row=r, column=3 + j, value=ct["name"])
    c.font, c.fill, c.alignment = HEAD, HEAD_FILL, Alignment(horizontal="center")
city_rows = [
    ("open", "First teaching year, index (1 = 2028-29)", NUM, "Lahore 2030-31, Karachi 2031-32, Islamabad 2032-33. Each opens only if the gate rules are met."),
    ("fee", "Fee level", X2, "Target families pay more in the three big cities; confirm with a fee survey of 10 comparable schools per city."),
    ("rent", "Building rent", X2, "Estimate; replace with three quotes per city."),
    ("sal", "Salaries", X2, "Teacher market is deeper but dearer in big cities."),
    ("capex", "Fit-out and equipment", X2, ""),
    ("enr", "Enrolment versus Faisalabad plan", X2, "Islamabad: smaller city, more established competition."),
    ("mkt", "Marketing", X2, ""),
    ("ops", "Utilities, IT and administration", X2, ""),
]
CR = {}
for key, label, fmt, note in city_rows:
    r += 1
    asm.cell(row=r, column=2, value=label)
    for j, ct in enumerate(E.CITIES):
        c = asm.cell(row=r, column=3 + j, value=ct[key])
        c.font, c.number_format = BLUE, fmt
        if key in ("fee", "rent"):
            c.fill = KEY_FILL
    asm.cell(row=r, column=7, value=note).alignment = Alignment(wrap_text=True)
    CR[key] = r
r += 2
asm.cell(row=r, column=2, value="Year labels").font = BOLD
r += 1
asm.cell(row=r, column=2, value="Year index")
YR = r
for i in range(E.N):
    asm.cell(row=r, column=3 + i, value=i).font = BLACK
    asm.cell(row=r + 1, column=3 + i, value=E.YEARS[i])
asm.cell(row=r + 1, column=2, value="Academic year")

# ------------------------------------------------------------------ Template
tp = sheet("Template", {"A": 3, "B": 52, **{c: 13 for c in COLS}})
tp["B2"], tp["B2"].font = "Faisalabad campus plan by campus year (from the Faisalabad model)", TITLE
tp["B3"] = "Years 0-10 are carried from the Faisalabad model (green). Years 11-14 extend each line at its growth rate (black)."
TR = {}
r = 5
for s, sname in zip(["worst", "base", "best"], ["Worst", "Base", "Best"]):
    head(tp, r, [f"Y{t}" for t in range(E.T)], f"{sname} case", "")
    rows = E.FSD["rows"][s]
    for key, name, _, g, _ in E.ROWS:
        r += 1
        tp.cell(row=r, column=2, value=name)
        vals = [x or 0 for x in rows[name]]
        for t in range(E.T):
            c = tp.cell(row=r, column=3 + t)
            if t < len(vals):
                c.value, c.font = vals[t], GREEN
            else:
                prev = f"{COLS[t - 1]}{r}"
                if key in ("preopen", "deposit"):
                    c.value = 0
                elif key == "students":
                    c.value = f"={prev}"
                else:
                    rate = A["template_fee_inc"] if g == "fee" else (A["tpl_rent_inc"] if key == "rent" else A["tpl_sal_inc"] if key in E.PAY else A["tpl_other_inc"])
                    c.value = f"={prev}*(1+{rate})"
                c.font = BLACK
            c.number_format = PKR
        TR[(s, key)] = r
    r += 2

# ------------------------------------------------------------------ campus sheets
CS = {}
for j, ct in enumerate(E.CITIES):
    col = get_column_letter(3 + j)
    ws = sheet(ct["name"], {"A": 3, "B": 50, **{c: 13 for c in COLS}})
    ws["B1"], ws["B1"].font = f"{ct['name']} campus", TITLE
    head(ws, 3, E.YEARS, "Line", "")
    ws.cell(row=4, column=2, value="Campus year (0 = pre-opening; blank = not yet started)")
    for i, cc in enumerate(COLS):
        ws.cell(row=4, column=3 + i, value=f"=Assumptions!{cc}${YR}-(Assumptions!${col}${CR['open']}-1)")
    fac = lambda k: f"Assumptions!${col}${CR[k]}"
    rr = 5
    R = {}
    for key, name, fx, _, kind in E.ROWS:
        rr += 1
        ws.cell(row=rr, column=2, value=name)
        f = "*".join(fac(p) for p in fx.split("*"))
        for i, cc in enumerate(COLS):
            t = f"{cc}$4"
            pick = "CHOOSE({sel},{w},{b},{x})".format(
                sel=A["sel"],
                w=f"INDEX(Template!$C${TR[('worst', key)]}:${LASTC}${TR[('worst', key)]},{t}+1)",
                b=f"INDEX(Template!$C${TR[('base', key)]}:${LASTC}${TR[('base', key)]},{t}+1)",
                x=f"INDEX(Template!$C${TR[('best', key)]}:${LASTC}${TR[('best', key)]},{t}+1)")
            k = f"(Assumptions!${col}${CR['open']}-1)"
            if kind == "rev":
                adj = f"*(1+{A['new_fee_infl']})^{k}*IF({t}>=2,((1+{A['fee_inc']})/(1+{A['template_fee_inc']}))^({t}-1),1)"
            elif kind == "count":
                adj = ""
            else:
                adj = f"*(1+{A['cost_infl']})^{k}"
                if kind == "cost" and key != "preopen":
                    grp = "sal" if key in E.PAY else "rent" if key == "rent" else "other"
                    adj += f"*IF({t}>=2,((1+{A[grp + '_inc']})/(1+{A['tpl_' + grp + '_inc']}))^({t}-1),1)"
            c = ws.cell(row=rr, column=3 + i, value=f"=IF(OR({t}<0,{t}>14),0,{pick}*{f}{adj})")
            c.number_format = PKR
        R[key] = rr
    rr += 2
    for key, label, formula in [
        ("revenue", "Total revenue", lambda cc: "=" + "+".join(f"{cc}{R[k]}" for k in E.REV)),
        ("opex", "Total running costs", lambda cc: "=" + "+".join(f"{cc}{R[k]}" for k in E.COST)),
        ("ebitda", "Campus operating profit (EBITDA)", lambda cc: f"={cc}{{revenue}}-{cc}{{opex}}"),
        ("margin", "Operating margin", lambda cc: f"=IF({cc}{{revenue}}=0,0,{cc}{{ebitda}}/{cc}{{revenue}})"),
        ("campus_cf", "Campus cash flow before tax (EBITDA - capex - deposit)", lambda cc: f"={cc}{{ebitda}}-{cc}{R['capex']}-{cc}{R['deposit']}"),
        ("campus_cum", "Cumulative campus cash flow", lambda cc: f"={cc}{{campus_cf}}" if cc == "C" else f"={COLS[COLS.index(cc) - 1]}{{campus_cum}}+{cc}{{campus_cf}}"),
    ]:
        ws.cell(row=rr, column=2, value=label).font = BOLD
        for i, cc in enumerate(COLS):
            c = ws.cell(row=rr, column=3 + i, value=formula(cc))
            c.number_format = PCT if key == "margin" else PKR
            c.border = TOP
        R[key] = rr
        rr += 1
    for row in ws.iter_rows(min_row=rr - 6, max_row=rr - 1, min_col=3):
        for c in row:
            if isinstance(c.value, str):
                c.value = c.value.format(**{k: v for k, v in R.items()})
    CS[ct["name"]] = R

# ------------------------------------------------------------------ Group
gp = sheet("Group", {"A": 3, "B": 50, **{c: 13 for c in COLS}})
gp["B1"], gp["B1"].font = "Brevo group: all campuses and the central office", TITLE
head(gp, 3, E.YEARS, "Line", "")
G = {}
rr = 4
def grow(key, label, fn, fmt=PKR, bold=False):
    global rr
    rr += 1
    G[key] = rr
    gp.cell(row=rr, column=2, value=label).font = BOLD if bold else BLACK
    for i, cc in enumerate(COLS):
        c = gp.cell(row=rr, column=3 + i, value=fn(i, cc))
        c.number_format = fmt
        if bold:
            c.border = TOP
    G[key] = rr

names = [ct["name"] for ct in E.CITIES]
q = lambda n: f"'{n}'" if " " in n else n
for n in names:
    grow("st_" + n, f"Students, {n}", lambda i, cc, n=n: f"={q(n)}!{cc}{CS[n]['students']}", NUM)
grow("students", "Total students", lambda i, cc: "=" + "+".join(f"{cc}{G['st_' + n]}" for n in names), NUM, True)
rr += 1
for n in names:
    grow("rev_" + n, f"Revenue, {n}", lambda i, cc, n=n: f"={q(n)}!{cc}{CS[n]['revenue']}")
grow("revenue", "Total revenue", lambda i, cc: "=" + "+".join(f"{cc}{G['rev_' + n]}" for n in names), PKR, True)
rr += 1
for n in names:
    grow("eb_" + n, f"Campus operating profit, {n}", lambda i, cc, n=n: f"={q(n)}!{cc}{CS[n]['ebitda']}")
grow("active", "Campuses open or preparing", lambda i, cc: "=" + "+".join(f"IF(OR({q(n)}!{cc}{CS[n]['revenue']}>0,{q(n)}!{cc}{CS[n]['opex']}>0),1,0)" for n in names), NUM)
grow("central", "Central office cost", lambda i, cc: f"=IF(Assumptions!{cc}${YR}>={A['co_start']},({A['co_fixed']}+{A['co_per_campus']}*{cc}{G['active']})*(1+{A['co_growth']})^(Assumptions!{cc}${YR}-{A['co_start']}),0)")
grow("ebitda", "Group operating profit (EBITDA)", lambda i, cc: "=" + "+".join(f"{cc}{G['eb_' + n]}" for n in names) + f"-{cc}{G['central']}", PKR, True)
grow("margin", "Group operating margin", lambda i, cc: f"=IF({cc}{G['revenue']}=0,0,{cc}{G['ebitda']}/{cc}{G['revenue']})", PCT)
rr += 1
grow("setup", "Central office set-up (one-off)", lambda i, cc: f"=IF(Assumptions!{cc}${YR}={A['co_start']},{A['co_setup']},0)")
grow("depr", "Depreciation", lambda i, cc: "=" + "+".join(f"{q(n)}!{cc}{CS[n]['depr']}" for n in names) + f"+IF(AND(Assumptions!{cc}${YR}>{A['co_start']},Assumptions!{cc}${YR}<={A['co_start']}+5),{A['co_setup']}/5,0)")
grow("pbt", "Profit before tax", lambda i, cc: f"={cc}{G['ebitda']}-{cc}{G['depr']}", PKR, True)
grow("loss_bf", "Tax losses brought forward", lambda i, cc: "=0")
grow("taxable", "Taxable profit after using losses", lambda i, cc: f"=MAX(0,{cc}{G['pbt']}-{cc}{G['loss_bf']})")
grow("loss_cf", "Tax losses carried forward", lambda i, cc: f"=MAX(0,{cc}{G['loss_bf']}-{cc}{G['pbt']})")
grow("tax", "Tax", lambda i, cc: f"={cc}{G['taxable']}*{A['tax']}")
grow("net", "Net profit after tax", lambda i, cc: f"={cc}{G['pbt']}-{cc}{G['tax']}", PKR, True)
rr += 1
grow("capex", "Capital investment (all campuses)", lambda i, cc: "=" + "+".join(f"{q(n)}!{cc}{CS[n]['capex']}" for n in names))
grow("deposit", "Rent deposits", lambda i, cc: "=" + "+".join(f"{q(n)}!{cc}{CS[n]['deposit']}" for n in names))
grow("fcf", "Group free cash flow (before new money)", lambda i, cc: f"={cc}{G['ebitda']}-{cc}{G['tax']}-{cc}{G['capex']}-{cc}{G['deposit']}-{cc}{G['setup']}", PKR, True)
grow("cum", "Cumulative free cash flow", lambda i, cc: f"={cc}{G['fcf']}" if i == 0 else f"={COLS[i - 1]}{G['cum']}+{cc}{G['fcf']}", PKR, True)
grow("pay_flag", "Helper: year cumulative cash turns positive after the low point", lambda i, cc: f"=IF(AND({cc}{G['cum']}>=0,COLUMN()>MATCH(MIN($C{G['cum']}:${LASTC}{G['cum']}),$C{G['cum']}:${LASTC}{G['cum']},0)+2),1,0)", NUM)
# fix the loss link: loss brought forward = previous year's carried forward
for i, cc in enumerate(COLS):
    if i:
        gp.cell(row=G["loss_bf"], column=3 + i, value=f"={COLS[i - 1]}{G['loss_cf']}")

# ------------------------------------------------------------------ Summary
sm = sheet("Summary", {"A": 3, "B": 60, "C": 18, "D": 18, "E": 18, "F": 18})
sm["B2"], sm["B2"].font = "Summary", TITLE
sm["B3"] = '="Scenario shown: "&Assumptions!D5'
cum = f"Group!$C${G['cum']}:${LASTC}${G['cum']}"
yrs = f"Assumptions!$C${YR + 1}:${LASTC}${YR + 1}"
items = [
    ("Peak funding need (lowest cumulative cash), PKR", f"=-MIN({cum})", PKR),
    ("Year of the low point", f"=INDEX({yrs},MATCH(MIN({cum}),{cum},0))", None),
    ("Owner's money already committed, PKR", f"={A['owner']}", PKR),
    ("Investor money needed beyond the owner's, PKR", f"=MAX(0,-MIN({cum})-{A['owner']})", PKR),
    ("Group payback year (cumulative cash back above zero)", f'=IFERROR(INDEX({yrs},MATCH(1,Group!$C${G["pay_flag"]}:${LASTC}${G["pay_flag"]},0)),"After 2041-42")', None),
    ("Students in 2041-42", f"=Group!{LASTC}{G['students']}", NUM),
    ("Revenue in 2041-42, PKR", f"=Group!{LASTC}{G['revenue']}", PKR),
    ("Group operating profit in 2041-42, PKR", f"=Group!{LASTC}{G['ebitda']}", PKR),
    ("Group operating margin in 2041-42", f"=Group!{LASTC}{G['margin']}", PCT),
]
r = 5
for label, fml, fmt in items:
    sm.cell(row=r, column=2, value=label)
    c = sm.cell(row=r, column=3, value=fml)
    if fmt:
        c.number_format = fmt
    r += 1
r += 1
sm.cell(row=r, column=2, value="Per campus (selected scenario)").font = BOLD
r += 1
for j, n in enumerate(names):
    c = sm.cell(row=r, column=3 + j, value=n)
    c.font, c.fill = HEAD, HEAD_FILL
for label, fn, fmt in [
    ("Peak cash need of the campus on its own, PKR", lambda n: f"=-MIN({q(n)}!$C${CS[n]['campus_cum']}:${LASTC}${CS[n]['campus_cum']})", PKR),
    ("Students in 2041-42", lambda n: f"={q(n)}!{LASTC}{CS[n]['students']}", NUM),
    ("Operating margin in 2041-42", lambda n: f"={q(n)}!{LASTC}{CS[n]['margin']}", PCT),
]:
    r += 1
    sm.cell(row=r, column=2, value=label)
    for j, n in enumerate(names):
        c = sm.cell(row=r, column=3 + j, value=fn(n))
        c.number_format = fmt

for ws in wb.worksheets:
    ws.freeze_panes = "C4" if ws.title in names + ["Group"] else None
wb.save(OUT)
print("wrote", OUT, "group rows", G["cum"])
