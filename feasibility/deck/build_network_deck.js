// Build the Brevo network expansion investor deck (PowerPoint).
// Usage: node build_network_deck.js <network_results.json> <out.pptx>
const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const [jsonPath, outPath] = process.argv.slice(2);
const D = JSON.parse(fs.readFileSync(jsonPath, "utf8"));
const ROOT = path.resolve(__dirname, "..", "..");
const img = (p) => "image/" + (p.endsWith(".png") ? "png" : "jpeg") + ";base64," + fs.readFileSync(path.join(ROOT, p)).toString("base64");

const THEME = {
  name: "Brevo",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "2A1418", lt1: "FFFFFF", dk2: "6E1F2F", lt2: "F5EEE6",
    accent1: "6E1F2F", accent2: "C2A15A", accent3: "3E4249", accent4: "A8843E", accent5: "B3261E", accent6: "2E6B3F",
    hlink: "6E1F2F", folHlink: "A8843E",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "Brevo School: network expansion";
pres.author = "Brevo School";
pres.company = "Brevo School";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

const M = (v) => Number(v) / 1e6;
const cr = (v) => (Number(v) / 1e7).toFixed(1);
const f1 = (v) => (v < 0 ? `(${Math.abs(v).toFixed(1)})` : v.toFixed(1));
const YRS = ["Y1", "Y2", "Y3", "Y4", "Y5", "Y6", "Y7", "Y8", "Y9", "Y10"];
const crestRev = img("brand/logo/png/brevo-crest-reverse.png");
const crest = img("brand/logo/png/brevo-crest.png");
const hRev = img("brand/logo/png/brevo-logo-horizontal-reverse.png");

// ------------------------------------------------------------------ layouts
pres.defineSlideMaster({
  title: "Title dark",
  background: { color: C.background2 },
  objects: [
    { rect: { x: 0, y: 0, w: 10, h: 5.625, fill: { color: C.text2 } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 2.2, w: 6.2, h: 1.5, fontSize: 36, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.8, w: 6.2, h: 1.1, fontSize: 16, color: C.background2, valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "Closing dark",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.5, w: 6.2, h: 0.8, fontSize: 36, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 1.5, w: 6.4, h: 3.5, fontSize: 18, color: C.background2, valign: "top", margin: 0, paraSpaceAfter: 10 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "Content",
  background: { color: C.background1 },
  margin: [0.5, 0.5, 0.6, 0.5],
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 8.5, h: 0.8, fontSize: 22, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "Brevo School · Network expansion study · December 2026", options: { x: 0.5, y: 5.22, w: 6, h: 0.25, fontSize: 10, color: C.accent3, margin: 0 } } },
    { image: { x: 9.18, y: 0.3, w: 0.38, h: 0.395, data: crest } },
  ],
  slideNumber: { x: 9.1, y: 5.2, w: 0.4, h: 0.25, fontSize: 10, color: C.accent3, align: "right" },
});

const sec = (t) => pres.addSection({ title: t });
let section = "";
const slide = (master) => pres.addSlide({ masterName: master, sectionTitle: section });
const title = (s, t) => s.addText(t, { placeholder: "title" });
const txt = (s, t, o) => s.addText(t, Object.assign({ isTextBox: true, fontSize: 14, color: C.text1, margin: 0, valign: "top" }, o));

// stat card
function stat(s, x, y, w, big, label, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 1.25, rectRadius: 0.06, fill: { color: opts.dark ? C.text2 : C.background2 }, line: { color: opts.dark ? C.text2 : C.background2 }, objectName: "stat " + label });
  txt(s, big, { x: x + 0.2, y: y + 0.17, w: w - 0.4, h: 0.55, fontFace: THEME.headFontFace, fontSize: 22, bold: true, color: opts.warn ? C.accent5 : opts.dark ? C.background1 : C.text2 });
  txt(s, label, { x: x + 0.2, y: y + 0.75, w: w - 0.4, h: 0.4, fontSize: 12, color: opts.dark ? C.background2 : C.accent3 });
}
// card with heading
function card(s, x, y, w, h, head, body, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.06, fill: { color: opts.fill || C.background2 }, line: { color: opts.fill || C.background2 }, objectName: "card " + head });
  txt(s, head, { x: x + 0.2, y: y + 0.15, w: w - 0.4, h: 0.35, fontSize: 15, bold: true, color: opts.headColor || C.text2 });
  if (body) txt(s, body, { x: x + 0.2, y: y + 0.55, w: w - 0.4, h: h - 0.65, fontSize: 13, color: opts.bodyColor || C.text1 });
}
const chartBase = (o) => Object.assign({
  catAxisLabelColor: HEX.accent3, valAxisLabelColor: HEX.accent3, catAxisLabelFontSize: 11, valAxisLabelFontSize: 11,
  catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", titleFontFace: "+mn-lt",
  valGridLine: { color: "E6DEDA", size: 0.75 }, catGridLine: { style: "none" }, dataLabelFontSize: 10, dataLabelColor: HEX.dk1,
  legendFontSize: 11, legendColor: HEX.dk1,
}, o);


const T = D.target.base, TB = D.target.best, TW = D.target.worst, BB = D.base.base;
const KT = T.kpi, Y = D.years;
const crN = (v) => Math.round(Number(v) / 1e7);
const pct = (v) => Math.round(v * 100) + "%";
let s;

// 1 Title
s = slide("Title dark");
s.addImage({ data: hRev, x: 0.6, y: 0.6, w: 3.2, h: 0.95, sizing: { type: "contain", w: 3.2, h: 0.95 }, objectName: "Logo" });
title(s, "Brevo beyond Faisalabad: a four-campus network");
s.addText("Lahore · Karachi · Islamabad. Network expansion study for the Board and investors, December 2026", { placeholder: "body" });

// 2 Recommendation
s = slide("Content");
title(s, "One campus at a time, if each passes the opening rules");
stat(s, 0.5, 1.25, 2.1, crN(KT.peak) + " crore", "Peak funding need (" + KT.trough_year + ")", { dark: true });
stat(s, 2.75, 1.25, 2.1, crN(KT.investor_need) + " crore", "From investors, beyond the owner's 10 crore");
stat(s, 5.0, 1.25, 2.1, KT.payback, "Group pays back its cash");
stat(s, 7.25, 1.25, 2.1, T.group.students.slice(-1)[0].toLocaleString("en-US"), "Students at full size");
txt(s, [
  { text: "Open Lahore in 2030, Karachi in 2031 and Islamabad in 2032, each only after the campus before it passes eight opening rules.", options: { bullet: true, breakLine: true } },
  { text: "Target plan: big-city fees 10% above first estimates, rent 10% below, leases rising no more than 5% a year.", options: { bullet: true, breakLine: true } },
  { text: "On today's unadjusted estimates the network needs " + crN(BB.kpi.peak) + " crore and only breaks even by 2042; not yet investable.", options: { bullet: true } },
], { x: 0.5, y: 2.85, w: 8.9, h: 2.2, fontSize: 15, paraSpaceAfter: 8 });

// 3 Fee cap
s = slide("Content");
title(s, "Fees can rise only about 5% a year, so costs must too");
const fc = D.faisalabad_cap;
const fhdr = ["Faisalabad campus on its own", "Peak cash need", "Pays back", "Margin, year 10"].map((t, j) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: j ? "center" : "left" } }));
const frows = fc.map((f, i) => [{ text: f.label }, { text: crN(f.peak) + " crore", options: { align: "center" } }, { text: f.payback, options: { align: "center", color: f.payback.startsWith("after") ? C.accent5 : C.text1, bold: f.payback.startsWith("after") } }, { text: pct(f.margin_y10), options: { align: "center" } }]);
s.addTable([fhdr, ...frows], { x: 0.5, y: 1.25, w: 9.0, colW: [4.8, 1.4, 1.4, 1.4], fontSize: 13, border: { type: "solid", color: "E6DEDA", pt: 0.75 }, rowH: 0.5, valign: "middle" });
txt(s, "Sindh: 5% limit upheld by the Supreme Court (2019). Punjab: Lahore High Court struck down 8% (2020). Islamabad: PEIRA allows 5%, up to 8% only with justification. Board rule proposed: salary rises about 6% and rent escalation 5–7%.", { x: 0.5, y: 3.6, w: 9.0, h: 1.2, fontSize: 14 });

// 4 Cities
s = slide("Content");
title(s, "Three cities, in this order");
card(s, 0.5, 1.2, 2.9, 3.8, "Lahore · 2030", "Largest premium market in Punjab, same regulator, two hours from Faisalabad. Toughest competition, so arrive with Faisalabad's results.\n\nFees 1.2× · rent 1.6×");
card(s, 3.55, 1.2, 2.9, 3.8, "Karachi · 2031", "Founder's home ground: staff, landlords and parents known. Keep well away from Deenway's three branches. Firmest 5% cap.\n\nFees 1.2× · rent 1.7×");
card(s, 6.6, 1.2, 2.9, 3.8, "Islamabad · 2032", "Higher incomes, strong demand for values-led schooling. Smaller city: 10% fewer students assumed. Highest rents.\n\nFees 1.3× · rent 1.8×");

// 5 Opening rules
s = slide("Content");
title(s, "A new campus opens only when all eight rules are met");
const rules = ["90% of planned students, two admission rounds running", "Fee collection 95%+, fewer than 8% leave each year", "Every campus covers running costs by its third year", "Parents 85%+ satisfied; Cambridge results on benchmark", "Principal has a year in a Brevo campus; 60% of senior teachers hired", "All the campus's money committed before the lease", "10-year lease, at most 10% every two years, deposit ≤ 6 months", "Registration and fee schedule approved before admissions"];
rules.forEach((r, i) => {
  const col = i % 2, row = Math.floor(i / 2), x = 0.5 + col * 4.55, y = 1.2 + row * 0.95;
  s.addShape(pres.shapes.OVAL, { x, y: y + 0.1, w: 0.5, h: 0.5, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: "rule " + (i + 1) });
  txt(s, String(i + 1), { x, y: y + 0.1, w: 0.5, h: 0.5, fontSize: 16, bold: true, color: C.background1, align: "center", valign: "middle" });
  txt(s, r, { x: x + 0.65, y, w: 3.75, h: 0.75, fontSize: 13.5, valign: "middle" });
});

// 6 Cash chart
s = slide("Content");
title(s, "Group cash: the low point comes in " + KT.trough_year);
const labs = Y.map((y) => y.slice(0, 4));
s.addChart(pres.charts.LINE, [
  { name: "Target, best", labels: labs, values: TB.group.cum.map((v) => +(v / 1e7).toFixed(1)) },
  { name: "Target plan", labels: labs, values: T.group.cum.map((v) => +(v / 1e7).toFixed(1)) },
  { name: "Unadjusted estimates", labels: labs, values: BB.group.cum.map((v) => +(v / 1e7).toFixed(1)) },
  { name: "Target, worst", labels: labs, values: TW.group.cum.map((v) => +(v / 1e7).toFixed(1)) },
], chartBase({ x: 0.5, y: 1.15, w: 6.4, h: 3.9, chartColors: [HEX.accent6, HEX.accent1, HEX.accent2, HEX.accent5], lineSize: 2.5, lineDataSymbol: "none", showLegend: true, legendPos: "b", valAxisTitle: "PKR crore, cumulative", showValAxisTitle: true, valAxisTitleFontSize: 11, valAxisTitleColor: HEX.accent3, catAxisLabelFrequency: 2, objectName: "Cumulative cash chart" }));
txt(s, [
  { text: "Target plan", options: { bold: true, color: C.text2, breakLine: true } },
  { text: "Low point " + crN(KT.peak) + " crore in " + KT.trough_year + "; pays back " + KT.payback + ".", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Worst case", options: { bold: true, color: C.accent5, breakLine: true } },
  { text: "The network never recovers, which is why the rules stop expansion after Faisalabad if it underperforms.", options: {} },
], { x: 7.1, y: 1.3, w: 2.4, h: 3.6, fontSize: 13 });

// 7 Levers
s = slide("Content");
title(s, "Big-city fees and rent decide whether the network pays");
const L = D.levers;
s.addChart(pres.charts.BAR, [{ name: "Value ÷ money put in", labels: L.map((l) => l.label.replace(/ \(.*\)/, "")), values: L.map((l) => +l.multiple.toFixed(1)) }],
  chartBase({ x: 0.5, y: 1.1, w: 9.0, h: 3.7, barDir: "bar", chartColors: [HEX.accent1], showValue: true, dataLabelFormatCode: '0.0"×"', valAxisHidden: true, valGridLine: { style: "none" }, catAxisOrientation: "maxMin", catAxisLabelFontSize: 11, barGapWidthPct: 45, objectName: "Levers chart" }));
txt(s, "Indicative value in 2041-42 (six times operating profit, plus or minus cash) divided by the peak money put in. Each bar changes one thing from the unadjusted estimates; the last bar is the target plan.", { x: 0.5, y: 4.8, w: 9.0, h: 0.4, fontSize: 11, color: C.accent3 });

// 8 Campus table
s = slide("Content");
title(s, "Each campus, target plan");
const ch = ["Campus", "Opens", "Own peak need", "Year-5 revenue", "Year-5 margin", "Pays back"].map((t, j) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: j ? "center" : "left" } }));
const cr2 = KT.per_campus.map((p) => [{ text: p.name, options: { bold: true } }, ...[p.opens, crN(p.peak) + " crore", crN(p.y5_rev) + " crore", pct(p.y5_margin), p.payback].map((t) => ({ text: t, options: { align: "center" } }))]);
s.addTable([ch, ...cr2], { x: 0.5, y: 1.25, w: 9.0, colW: [1.8, 1.3, 1.6, 1.6, 1.4, 1.3], fontSize: 14, border: { type: "solid", color: "E6DEDA", pt: 0.75 }, rowH: 0.55, valign: "middle" });
txt(s, "Central office from 2029-30: about 3.5 crore a year, rising with the network; about 5% of group revenue at full size.", { x: 0.5, y: 4.3, w: 9.0, h: 0.6, fontSize: 13, color: C.accent3 });

// 9 One at a time
s = slide("Content");
title(s, "One at a time limits the worst loss");
const aao = D.all_at_once, fw = D.base.worst.kpi.per_campus[0].peak;
const oh = ["Peak need, PKR crore", "One at a time", "All four in 2028"].map((t, j) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: j ? "center" : "left" } }));
const orow = [["Best", D.base.best.kpi.peak, aao.best.peak], ["Unadjusted estimates", BB.kpi.peak, aao.base.peak], ["Worst", fw, aao.worst.peak]].map(([a, b, c]) => [{ text: a, options: { bold: true } }, { text: String(crN(b)) + (a === "Worst" ? " (rules stop after Faisalabad)" : ""), options: { align: "center" } }, { text: String(crN(c)), options: { align: "center", color: a === "Worst" ? C.accent5 : C.text1, bold: a === "Worst" } }]);
s.addTable([oh, ...orow], { x: 0.5, y: 1.25, w: 9.0, colW: [3.0, 3.4, 2.6], fontSize: 14, border: { type: "solid", color: "E6DEDA", pt: 0.75 }, rowH: 0.55, valign: "middle" });
txt(s, "Opening together is slightly cheaper on paper, but bets " + crN(aao.worst.peak) + " crore before any campus has proved that parents choose Brevo, and needs four leadership teams and about 115 teachers in one year.", { x: 0.5, y: 3.7, w: 9.0, h: 1.1, fontSize: 14 });

// 10 Funding
s = slide("Content");
title(s, "Funding: one holding company, raised in rounds");
card(s, 0.5, 1.2, 4.4, 1.75, "Round 1 · 2029", "For Lahore and the central office, priced on Faisalabad's first two admission rounds.");
card(s, 5.1, 1.2, 4.4, 1.75, "Round 2 · 2030-31", "For Karachi and Islamabad, priced on Lahore's first year.");
card(s, 0.5, 3.1, 4.4, 1.9, "Shariah-compliant finance", "Ijarah for equipment and diminishing musharaka for fit-out can reduce the shares sold.");
card(s, 5.1, 3.1, 4.4, 1.9, "Governance", "Investor Board seats by shareholding; values and Tarbiyah decisions reserved for the founder and Board.");

// 11 Decisions
s = slide("Closing dark");
s.addText("Decisions needed", { placeholder: "title" });
s.addText([
  { text: "Adopt the eight opening rules as Board policy", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Adopt the cost rule and update the Faisalabad model to 5% fee rises", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Approve the order: Lahore, Karachi, Islamabad", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Commission fee surveys, property quotes and a legal opinion", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Set up the holding company before the first round", options: { bullet: { type: "number" } } },
], { placeholder: "body" });
s.addImage({ data: crestRev, x: 7.4, y: 1.4, w: 1.8, h: 1.87, objectName: "Crest" });

(async () => {
  await pres.writeFile({ fileName: outPath });
  await applyTheme(outPath, THEME);
  console.log("wrote", outPath);
})();
