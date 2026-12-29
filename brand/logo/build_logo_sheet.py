#!/usr/bin/env python3
"""Build the official logo standard page (brand/brevo-logo-official.html) from the logo SVGs."""
from pathlib import Path
L = Path("/home/user/School/brand/logo")
def sv(n): return (L / n).read_text().replace('role="img"', 'role="img" class="art"')

html = f'''<title>Brevo Official Logo</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Cinzel:wght@900&family=Marcellus&family=Outfit:wght@300;400;500;600&family=Noto+Nastaliq+Urdu:wght@500;600&display=swap">
<style>
/* Layout: a one-page logo standard — the official mark, then versions, rules, colour, type, local lockup, misuse, files. */
:root{{
  --bg:#FAF8F5; --surface:#FFFFFF; --fg:#2A1418; --muted:#6F5F60; --line:#E6DEDA;
  --claret:#6E1F2F; --gold:#C2A15A; --linen:#F5EEE6; --accent:#6E1F2F;
  --display:"Cormorant Garamond", Georgia, serif; --caps:"Marcellus", Georgia, serif;
  --sans:"Outfit", "Segoe UI", system-ui, sans-serif; --urdu:"Noto Nastaliq Urdu", "Noto Naskh Arabic", serif;
}}
@media (prefers-color-scheme: dark){{ :root:not([data-theme="light"]){{ --bg:#140C0E; --surface:#1E1416; --fg:#F2E9E6; --muted:#B4A3A3; --line:#3A2A2D; --accent:#E2BE76; color-scheme:dark }} }}
:root[data-theme="dark"]{{ --bg:#140C0E; --surface:#1E1416; --fg:#F2E9E6; --muted:#B4A3A3; --line:#3A2A2D; --accent:#E2BE76; color-scheme:dark }}
*{{box-sizing:border-box}}
body{{background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:16px;line-height:1.55}}
.wrap{{max-width:1120px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:40px 72px;display:flex;flex-direction:column;gap:64px}}
.eyebrow{{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}}
h1{{font-family:var(--display);font-weight:600;font-size:clamp(38px,6vw,60px);line-height:1.02;margin:6px 0 10px;text-wrap:balance}}
h2{{font-family:var(--display);font-weight:600;font-size:32px;margin:0 0 6px}}
.lede{{color:var(--muted);max-width:64ch;margin:0}}
section > p.lede{{margin-bottom:22px}}
.hero{{display:grid;grid-template-columns:1.1fr 1fr;gap:16px}}
.panel{{border-radius:6px;display:flex;align-items:center;justify-content:center;padding:44px 24px;min-width:0}}
.panel.light{{background:#FFFFFF;border:1px solid var(--line)}}
.panel.claret{{background:#6E1F2F}}
.panel.linen{{background:#F5EEE6}}
.art{{width:100%;height:auto;display:block}}
.hero .light .art{{max-width:330px}}
.status{{display:grid;gap:12px;align-content:center;padding:28px;border:1px solid var(--line);border-radius:6px;background:var(--surface)}}
.status dl{{display:grid;grid-template-columns:auto 1fr;gap:8px 18px;margin:0;font-size:15px}}
.status dt{{color:var(--muted)}} .status dd{{margin:0}}
.stamp{{display:inline-flex;align-items:center;gap:8px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.stamp::before{{content:"";width:9px;height:9px;border-radius:50%;background:var(--accent)}}
.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}
.card{{display:grid;gap:10px;min-width:0}}
.card .panel{{min-height:230px;padding:28px}}
.card .panel .art{{max-width:220px;max-height:200px}}
.card .panel.wide .art{{max-width:280px}}
.card h3{{margin:0;font-size:15px;font-weight:500}}
.card p{{margin:0;font-size:14px;color:var(--muted)}}
.rules{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.rule{{border:1px solid var(--line);border-radius:6px;background:var(--surface);padding:24px;display:grid;gap:14px;min-width:0}}
.rule h3{{margin:0;font-size:17px;font-weight:500}}
.clear{{position:relative;background:#fff;border:1px dashed #C9A9AE;padding:34px;display:flex;justify-content:center;border-radius:4px}}
.clear .art{{max-width:150px}}
.clear .x{{position:absolute;font-size:12px;color:#6E1F2F;font-family:var(--caps)}}
.clear .x.t{{top:8px;left:50%;transform:translateX(-50%)}} .clear .x.l{{left:10px;top:50%;transform:translateY(-50%)}}
.mins{{display:grid;gap:10px;font-size:14px}}
.mins div{{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:8px}}
.mins b{{font-weight:500}} .mins span{{color:var(--muted);font-variant-numeric:tabular-nums;text-align:right}}
.colours{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.sw{{border-radius:6px;overflow:hidden;border:1px solid var(--line);background:var(--surface)}}
.sw .c{{height:110px}}
.sw .m{{padding:12px 14px;display:grid;gap:2px;font-size:13px}}
.sw .m b{{font-size:15px;font-weight:500}}
.sw code{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:var(--muted)}}
.type{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}}
.ty{{border:1px solid var(--line);border-radius:6px;padding:22px;background:var(--surface);display:grid;gap:6px;min-width:0}}
.ty .s{{font-size:34px;line-height:1.2}}
.ty small{{color:var(--muted);font-size:13px}}
.ty .wmk .art{{height:34px;width:auto}}
.gate .en{{display:flex;align-items:flex-end;justify-content:center;gap:.4em}}
.gate .en .art{{height:.84em;width:auto;flex:none}}
.gate .en b{{font-family:Cinzel,serif;font-weight:900;line-height:.84;letter-spacing:.08em}}
.local{{display:grid;grid-template-columns:1.5fr 1fr;gap:16px}}
.gate{{background:#6E1F2F;border-radius:6px;padding:30px 26px;display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap}}
.gate .art{{width:96px;flex:none}}
.gate .t{{display:grid;gap:2px;text-align:center}}
.gate .en{{color:#F5EEE6;font-size:clamp(24px,3.6vw,34px)}}
.gate .ur{{font-family:var(--urdu);color:#D7BB7A;font-size:clamp(24px,3.6vw,32px);line-height:2}}
.gate .ct{{font-family:var(--sans);color:#D7BB7A;font-size:11px;letter-spacing:.32em}}
.verse{{background:#F5EEE6;border-radius:6px;padding:26px;display:grid;gap:4px;text-align:center;align-content:center}}
.verse .ur{{font-family:var(--urdu);color:#6E1F2F;font-size:30px;line-height:2.1}}
.verse .tr{{font-family:var(--display);font-style:italic;font-size:21px;color:#2A1418}}
.donts{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.dont .panel{{min-height:170px;padding:22px;position:relative;overflow:hidden}}
.dont .panel .art{{max-width:110px}}
.dont .panel::after{{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 1.5px),#C0392B calc(50% - 1.5px),#C0392B calc(50% + 1.5px),transparent calc(50% + 1.5px))}}
.dont p{{margin:8px 0 0;font-size:14px;color:var(--muted)}}
.files{{border:1px solid var(--line);border-radius:6px;overflow-x:auto;background:var(--surface)}}
table{{border-collapse:collapse;width:100%;font-size:14px;min-width:560px}}
th,td{{text-align:left;padding:11px 16px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{font-weight:500;color:var(--muted);font-size:12px;letter-spacing:.08em;text-transform:uppercase}}
td code{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}}
.note{{font-size:13px;color:var(--muted);max-width:80ch;margin:14px 0 0}}
@media (max-width:860px){{ .hero,.rules,.local,.type{{grid-template-columns:1fr}} .grid3{{grid-template-columns:1fr 1fr}} .colours,.donts{{grid-template-columns:1fr 1fr}} }}
@media (max-width:520px){{ .grid3{{grid-template-columns:1fr}} }}
</style>

<div class="wrap">
  <header>
    <span class="eyebrow">Brevo School · Brand standard · Version 1.0</span>
    <h1>The Brevo official logo</h1>
    <p class="lede">The Ghanta Ghar Crest is the official logo of Brevo School, Faisalabad. This sheet sets out its approved versions, colours, fonts and rules. Every sign, uniform, document and post should use these exact files.</p>
  </header>

  <section class="hero" aria-label="Official logo">
    <div class="panel light">{sv("brevo-logo-primary.svg")}</div>
    <div class="status">
      <span class="stamp">Approved · Official logo</span>
      <dl>
        <dt>Name</dt><dd>Brevo School</dd>
        <dt>Crest</dt><dd>Ghanta Ghar (Clock Tower) between olive branches, eight-point star above</dd>
        <dt>Motto</dt><dd>Adab · Ilm · Ihsan<br><span style="color:var(--muted);font-size:14px">Character · Knowledge · Excellence</span></dd>
        <dt>Colours</dt><dd>Brevo Claret and Old Gold</dd>
        <dt>Meaning</dt><dd>A school rooted in Faisalabad (the Clock Tower), growing in faith (the star) and in character (the olive)</dd>
      </dl>
    </div>
  </section>

  <section aria-labelledby="v">
    <h2 id="v">Approved versions</h2>
    <p class="lede">Use the primary logo wherever there is room. Use the horizontal logo for wide, short spaces, and the crest alone where space is very small. Never redraw or retype any part of it.</p>
    <div class="grid3">
      <div class="card"><div class="panel light">{sv("brevo-logo-primary.svg")}</div><h3>Primary · full colour</h3><p>Default for print, prospectus, website, letterhead.</p></div>
      <div class="card"><div class="panel claret">{sv("brevo-logo-primary-on-claret.svg")}</div><h3>Primary · on claret</h3><p>Gate sign, school vans, hoardings, stage backdrops.</p></div>
      <div class="card"><div class="panel linen">{sv("brevo-logo-mono-claret.svg")}</div><h3>Single colour · claret</h3><p>Rubber stamp, one-colour embroidery, engraving.</p></div>
      <div class="card"><div class="panel light">{sv("brevo-logo-horizontal.svg").replace('class="art"','class="art" style="max-width:280px"')}</div><h3>Horizontal</h3><p>Website header, email signature, ID cards, vehicle doors.</p></div>
      <div class="card"><div class="panel claret">{sv("brevo-logo-horizontal-reverse.svg").replace('class="art"','class="art" style="max-width:280px"')}</div><h3>Horizontal · reverse</h3><p>Dark website footer, video end-cards, banners.</p></div>
      <div class="card"><div class="panel claret">{sv("brevo-logo-mono-white.svg")}</div><h3>Single colour · white</h3><p>Over photographs, glass doors, one-colour printing on dark fabric.</p></div>
      <div class="card"><div class="panel light">{sv("brevo-crest.svg").replace('class="art"','class="art" style="max-width:130px"')}</div><h3>Crest alone</h3><p>Blazer pocket, tie, sports kit, cufflinks, certificate seal.</p></div>
      <div class="card"><div class="panel claret">{sv("brevo-crest-reverse.svg").replace('class="art"','class="art" style="max-width:130px"')}</div><h3>Crest alone · reverse</h3><p>Small use on claret: badges, lanyards, pin badges.</p></div>
      <div class="card"><div class="panel linen">{sv("brevo-app-icon.svg").replace('class="art"','class="art" style="max-width:150px;border-radius:30px"')}</div><h3>App icon &amp; social avatar</h3><p>Parent app, WhatsApp, Facebook, Instagram, Google profile.</p></div>
    </div>
  </section>

  <section aria-labelledby="r">
    <h2 id="r">Space and size</h2>
    <p class="lede">Give the logo room to breathe and never print it so small that the clock face disappears.</p>
    <div class="rules">
      <div class="rule">
        <h3>Clear space</h3>
        <div class="clear"><span class="x t">X</span><span class="x l">X</span>{sv("brevo-logo-primary.svg")}</div>
        <p style="margin:0;font-size:14px;color:var(--muted)"><b style="color:var(--fg);font-weight:500">X = the height of the motto ribbon.</b> Keep at least X of empty space on every side. No text, photo edge or other logo may enter it.</p>
      </div>
      <div class="rule">
        <h3>Minimum size</h3>
        <div class="mins">
          <div><b>Primary logo</b><span>30 mm wide in print · 120 px on screen</span></div>
          <div><b>Horizontal logo</b><span>45 mm wide · 180 px</span></div>
          <div><b>Crest alone</b><span>12 mm tall · 32 px</span></div>
          <div><b>Embroidery (blazer)</b><span>crest 60–70 mm tall</span></div>
          <div><b>Gate sign</b><span>crest at least 600 mm tall</span></div>
        </div>
        <p style="margin:0;font-size:14px;color:var(--muted)">Below these sizes, the motto and clock details fill in. Switch to the crest alone instead.</p>
      </div>
    </div>
  </section>

  <section aria-labelledby="c">
    <h2 id="c">Official colours</h2>
    <p class="lede">Claret is the Brevo colour. Use it generously on blazers, vans and gates so that it becomes recognisable across Faisalabad. Gold is the accent and should never dominate.</p>
    <div class="colours">
      <div class="sw"><div class="c" style="background:#6E1F2F"></div><div class="m"><b>Brevo Claret</b><code>HEX #6E1F2F</code><code>RGB 110 31 47</code><code>CMYK 0 72 57 57</code><code>Pantone 7421 C (nearest)</code></div></div>
      <div class="sw"><div class="c" style="background:#C2A15A"></div><div class="m"><b>Old Gold</b><code>HEX #C2A15A</code><code>RGB 194 161 90</code><code>CMYK 0 17 54 24</code><code>Pantone 7562 C (nearest)</code></div></div>
      <div class="sw"><div class="c" style="background:#F5EEE6"></div><div class="m"><b>Linen</b><code>HEX #F5EEE6</code><code>RGB 245 238 230</code><code>CMYK 0 3 6 4</code><code>Paper and backgrounds</code></div></div>
      <div class="sw"><div class="c" style="background:#2A1418"></div><div class="m"><b>Ink</b><code>HEX #2A1418</code><code>RGB 42 20 24</code><code>CMYK 0 52 43 84</code><code>Body text</code></div></div>
    </div>
    <p class="note">Pantone references are the nearest standard matches. Ask your printer to proof them against the HEX values before the first large print run, and give the embroiderer physical thread samples to approve.</p>
  </section>

  <section aria-labelledby="t">
    <h2 id="t">Official fonts</h2>
    <p class="lede">All four are free Google Fonts that may be used commercially, so every designer and printer can install them at no cost.</p>
    <div class="type">
      <div class="ty"><div class="s wmk">{sv("brevo-wordmark.svg")}</div><b>Cinzel Black with the Signature Star-O</b><small>The BREVO wordmark only. Always use the supplied artwork; never type it. The O is a drawn ring holding the crest's eight-point star. Where letters are under 1.5 cm tall (socks, caps, pens), use the plain-O file. Motto, captions and signage headings in capitals stay in Marcellus.</small></div>
      <div class="ty"><div class="s" style="font-family:var(--display);font-weight:600">Character comes first</div><b>Cormorant Garamond</b><small>Headlines in brochures, certificates and invitations.</small></div>
      <div class="ty"><div class="s" style="font-family:var(--sans);font-size:26px">Admissions open for Grade 3 to O Level</div><b>Outfit</b><small>Body text, forms, website, social posts and the "School · Faisalabad" line.</small></div>
      <div class="ty"><div class="s" lang="ur" dir="rtl" style="font-family:var(--urdu);font-size:28px;line-height:2">بریوو اسکول</div><b>Noto Nastaliq Urdu</b><small>All Urdu text: signage, circulars to parents, the tagline.</small></div>
    </div>
  </section>

  <section aria-labelledby="u">
    <h2 id="u">Bilingual lockup for Faisalabad</h2>
    <p class="lede">For the main gate, vans and city hoardings, show the Urdu name beside the English one so that parents and grandparents recognise the school at a glance.</p>
    <div class="local">
      <div class="gate">{sv("brevo-crest-reverse.svg")}<div class="t"><span class="en">{sv("brevo-wordmark.svg").replace("#6E1F2F","#F5EEE6").replace("#C2A15A","#C9A962")}<b>SCHOOL</b></span><span class="ur" lang="ur" dir="rtl">بریوو اسکول</span><span class="ct">FAISALABAD</span></div></div>
      <div class="verse"><span class="ur" lang="ur" dir="rtl">ادب پہلا قرینہ ہے</span><span class="tr">"Adab is the first grace."</span></div>
    </div>
  </section>

  <section aria-labelledby="d">
    <h2 id="d">Never do this</h2>
    <p class="lede">Each of these makes the school look careless. Always use the supplied files, unchanged.</p>
    <div class="donts">
      <div class="dont"><div class="panel light">{sv("brevo-logo-primary.svg").replace('class="art"','class="art" style="transform:scaleX(1.45)"')}</div><p>Don't stretch or squash it.</p></div>
      <div class="dont"><div class="panel light">{sv("brevo-logo-primary.svg").replace('class="art"','class="art" style="filter:hue-rotate(140deg) saturate(1.4)"')}</div><p>Don't change the colours.</p></div>
      <div class="dont"><div class="panel light">{sv("brevo-logo-primary.svg").replace('class="art"','class="art" style="transform:rotate(-14deg)"')}</div><p>Don't rotate or tilt it.</p></div>
      <div class="dont"><div class="panel" style="background:#C9A962">{sv("brevo-logo-primary.svg")}</div><p>Don't place it on gold or a busy photo.</p></div>
    </div>
  </section>

  <section aria-labelledby="f">
    <h2 id="f">Logo files</h2>
    <p class="lede">The master files are in the project folder <code>brand/logo/</code>. SVG is the master for printers, sign-makers and embroiderers (it scales to any size). PNG (transparent, 2000 px) is for Word, PowerPoint, WhatsApp and social media.</p>
    <div class="files">
      <table>
        <thead><tr><th>File</th><th>Use</th></tr></thead>
        <tbody>
          <tr><td><code>brevo-logo-primary.svg / .png</code></td><td>Main logo, full colour on white or linen</td></tr>
          <tr><td><code>brevo-logo-primary-on-claret.svg / .png</code></td><td>Main logo on its claret panel</td></tr>
          <tr><td><code>brevo-logo-horizontal.svg / .png</code></td><td>Website header, letterhead, ID cards</td></tr>
          <tr><td><code>brevo-logo-horizontal-reverse.svg / .png</code></td><td>Horizontal logo on claret or dark backgrounds</td></tr>
          <tr><td><code>brevo-logo-mono-claret / black / white</code></td><td>One-colour stamp, embroidery, engraving, photocopies, over photos</td></tr>
          <tr><td><code>brevo-wordmark.svg / -reverse.svg</code></td><td>BREVO wordmark alone for signs, vans, sleeves and embroidery</td></tr>
          <tr><td><code>brevo-wordmark-plain-o.svg</code></td><td>Wordmark for letters under 1.5 cm tall, where the star would fill in</td></tr>
          <tr><td><code>brevo-crest.svg / brevo-crest-reverse.svg</code></td><td>Crest alone for blazer, tie, kit and small spaces</td></tr>
          <tr><td><code>brevo-app-icon.svg / .png</code></td><td>App icon and social media profile picture (1024 px PNG)</td></tr>
          <tr><td><code>build_logo.py</code></td><td>Regenerates every file from one source, e.g. if the motto or colours change</td></tr>
        </tbody>
      </table>
    </div>
    <p class="note">All lettering in the SVG files is converted to outlines, so the logo looks identical even on a computer without the fonts. Before you register the logo as a trademark with IPO Pakistan, have the files checked by your trademark agent.</p>
  </section>
</div>
'''
Path("/home/user/School/brand/brevo-logo-official.html").write_text(html)
print("ok", len(html))
