"""Builds brand/brevo-wordmark-options.html: bolder BREVO wordmark options for approval."""
import pathlib, re
here = pathlib.Path(__file__).parent
def svg(name):
    s = (here / name).read_text()
    s = re.sub(r'<title>.*?</title>', '', s)
    return re.sub(r'\swidth="\d+" height="\d+"', '', s, count=1)
crest, crest_r = svg('brevo-crest.svg'), svg('brevo-crest-reverse.svg')

# star-O: a heavy ring with the crest's eight-point star inside
STAR_O = ('<svg class="o" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" '
          'stroke="currentColor" stroke-width="20"/><g fill="var(--star)"><rect x="35" y="35" width="30" height="30"/>'
          '<rect x="35" y="35" width="30" height="30" transform="rotate(45 50 50)"/></g></svg>')

opts = [
  dict(k='now', t='Current: Marcellus', f="'Marcellus'", w=400, ls=.22, vis=2, emb=2, uni=3,
       n='The approved wordmark today. Elegant, but its thin strokes fade at a distance and thread poorly below 3 cm.'),
  dict(k='a', t='A. Roman Black', f="'Cinzel'", w=900, ls=.12, vis=5, emb=4, uni=3,
       n='Heavy Roman capitals, the lettering of old universities and monuments. Keeps the classic feel and reads from across the road.'),
  dict(k='b', t='B. Slab', f="'Roboto Slab'", w=800, ls=.14, vis=5, emb=5, uni=2,
       n='Thick, even strokes with square serifs. The safest choice for embroidery, badges, caps and vans; feels sturdy, less refined.'),
  dict(k='c', t='C. Modern Sans', f="'Montserrat'", w=800, ls=.2, vis=5, emb=5, uni=2,
       n='Wide geometric capitals. Very clean on screens and sportswear, but it looks like many modern brands and loses the heritage tone.'),
  dict(k='d', t='D. High Contrast', f="'Playfair Display'", w=900, ls=.1, vis=4, emb=2, uni=3,
       n='Fashion-style contrast between thick and thin. Striking in print, but the hairlines break up in stitching and small sizes.'),
  dict(k='e', t='E. Bookish Serif', f="'Libre Baskerville'", w=700, ls=.12, vis=4, emb=3, uni=2,
       n='Warm traditional book lettering. Readable and calm, but less distinctive than the others.'),
  dict(k='f', t='F. Signature Star-O', f="'Cinzel'", w=900, ls=.12, vis=5, emb=4, uni=5, star=True,
       n='Option A with the crest\u2019s eight-point star set inside the O. Only Brevo has it, and it links the name to the crest. Below 1.5 cm the plain O is used.'),
]

def word(o, size_cls):
    if o.get('star'):
        return f'<span class="wm {size_cls}" style="font-family:{o["f"]};font-weight:{o["w"]};letter-spacing:{o["ls"]}em">BREV{STAR_O}</span>'
    return f'<span class="wm {size_cls}" style="font-family:{o["f"]};font-weight:{o["w"]};letter-spacing:{o["ls"]}em">BREVO</span>'

def bars(o):
    rows = [('Seen from far', o['vis']), ('Embroidery', o['emb']), ('Unique to Brevo', o['uni'])]
    return ''.join(f'<div class="bar"><span>{l}</span><i><b style="width:{v*20}%"></b></i><em>{v}/5</em></div>' for l, v in rows)

show = [opts[-1]] + opts[1:-1]
cards = ''.join(f'''
<article class="card{' rec' if o['k']=='f' else ''}" id="opt-{o['k']}">
  <h2>{o['t']}{' <small>Recommended</small>' if o['k']=='f' else ''}</h2>
  <div class="lock">{crest}{word(o,'lg')}<span class="sub">SCHOOL · FAISALABAD</span></div>
  <div class="claret">{word(o,'md')}</div>
  <div class="fabric"><div class="badge">{crest_r}{word(o,'sm')}</div><span>Blazer pocket, about 2 cm letters</span></div>
  <div class="tiny">{word(o,'xs')}<span>Size of a WhatsApp profile name</span></div>
  {bars(o)}
  <p>{o['n']}</p>
</article>''' for o in show)

html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brevo wordmark options</title>
<meta name="claude:search" content="A comparison sheet of seven lettering styles for the BREVO school wordmark, each shown under the claret and gold clock-tower crest, reversed on claret, as a blazer badge on fabric and at a very small size. Bars rate each style for distance reading, embroidery and uniqueness. A logo type study, font comparison or brand lettering review.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@900&family=Libre+Baskerville:wght@700&family=Marcellus&family=Montserrat:wght@800&family=Outfit:wght@400;500;600&family=Playfair+Display:wght@900&family=Roboto+Slab:wght@800&display=swap" rel="stylesheet">
<style>
:root{{--cl:#6E1F2F;--gd:#C2A15A;--ink:#2a1a1e;--bg:#fff;--star:var(--gd)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;color-scheme:light;background:var(--bg);color:var(--ink);font:16px/1.55 Outfit,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--cl);color:#fff;padding:40px 20px 34px}}
header div,main,footer{{max-width:1240px;margin:0 auto}}
h1{{font:600 clamp(32px,5vw,48px)/1.05 Outfit,sans-serif;margin:0 0 12px}}
header p{{max-width:68ch;margin:0;color:#f3e6d8;font-size:17px}}
header .hero{{display:flex;gap:28px;align-items:center;flex-wrap:wrap;margin-top:26px}}
header .hero svg{{width:84px}}
.today{{margin-top:18px!important;font-size:15px!important}} .today .wm{{color:#fff;font-size:22px}}
.hero .wm{{color:#fff;font-size:clamp(48px,10vw,96px)}}
main{{padding:28px 16px;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,370px),1fr));gap:22px}}
.card{{border:1px solid #e6dcd2;border-radius:14px;padding:20px;display:flex;flex-direction:column;gap:14px;background:#fff}}
.card.rec{{border:2px solid var(--gd);box-shadow:0 6px 24px #6e1f2f1f}}
h2{{font:600 20px/1.2 Outfit,sans-serif;margin:0;color:var(--cl);display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
h2 small{{font-size:13px;background:var(--gd);color:#fff;border-radius:99px;padding:2px 10px}}
.lock{{display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 0 4px}}
.lock svg{{width:92px}}
.wm{{display:inline-flex;align-items:baseline;line-height:1;white-space:nowrap;color:var(--cl)}}
.wm .o{{width:.72em;height:.72em;margin-left:.03em;flex:none}}
.lg{{font-size:54px}} .md{{font-size:38px}} .sm{{font-size:17px}} .xs{{font-size:13px}}
.sub{{font:500 12px Outfit,sans-serif;letter-spacing:.24em;color:var(--gd)}}
.claret{{background:var(--cl);border-radius:10px;padding:18px;text-align:center}}
.claret .wm{{color:#fff}}
.fabric{{background:#2b2b30 repeating-linear-gradient(45deg,#ffffff07 0 2px,transparent 2px 5px);border-radius:10px;padding:16px;display:flex;align-items:center;gap:16px;flex-wrap:wrap;color:#cfc6bd;font-size:13px}}
.badge{{display:flex;flex-direction:column;align-items:center;gap:4px}}
.badge svg{{width:40px}} .badge .wm{{color:var(--gd)}} .fabric .badge .o{{--star:var(--gd)}}
.fabric .wm{{--star:#2b2b30}}
.claret .wm{{--star:var(--gd)}}
.tiny{{display:flex;align-items:center;gap:14px;font-size:13px;color:#7a6a6e}}
.bar{{display:grid;grid-template-columns:8.5em minmax(0,1fr) 2.5em;align-items:center;gap:10px;font-size:14px}}
.bar i{{height:9px;background:#f1e9e1;border-radius:9px;overflow:hidden}}
.bar b{{display:block;height:100%;background:var(--cl)}}
.rec .bar b{{background:var(--gd)}}
.bar em{{font-style:normal;color:#7a6a6e;text-align:right}}
.card p{{margin:0;font-size:15px}}
footer{{padding:6px 16px 40px;font-size:15px;color:#5d4b50}}
footer h3{{font:600 20px Outfit,sans-serif;color:var(--cl);margin:0 0 6px}}
</style></head><body>
<header><div>
<h1>A bolder BREVO wordmark</h1>
<p>Six bolder lettering styles for the name, each tested where it has to work: under the crest, reversed on claret, as a blazer badge on fabric and at a tiny size. The crest, colours and everything else stay as approved. My recommendation is F, the Signature Star-O.</p>
<div class="hero">{crest_r}{word(opts[-1],'')}</div>
<p class="today">Today\u2019s wordmark, for comparison: {word(opts[0],'td')}. Its thin strokes fade at a distance and do not stitch well below 3 cm.</p>
</div></header>
<main>{cards}</main>
<footer><h3>What happens after you choose</h3>
<p>I redraw the chosen letters as outlines, then rebuild every logo file (primary, horizontal, single colour, app icon), the trademark JPG, stationery, signage artwork, social templates, report and deck. The uniform and signage photos show the old lettering; regenerating them uses about 15 image credits, and I will ask before doing it.</p>
<p>If you file the trademark with the new wordmark, use the new JPG.</p></footer>
</body></html>'''
(here.parent / 'brevo-wordmark-options.html').write_text(html)
print('ok', len(html))
