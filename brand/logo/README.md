# Brevo School: official logo files

Official logo: **Ghanta Ghar Crest**, approved as the official mark. Version 1.1 (December 2026): bolder wordmark, the **Signature Star-O**.
The full usage standard is in `../brevo-logo-official.html`.

| File | Use |
|---|---|
| `brevo-logo-primary.svg` | Main logo, full colour on white or linen |
| `brevo-logo-primary-on-claret.svg` | Main logo on its claret panel (gate, vans, hoardings) |
| `brevo-logo-horizontal.svg` / `-reverse.svg` | Website header, letterhead, ID cards / dark backgrounds |
| `brevo-logo-mono-claret.svg` / `-black.svg` / `-white.svg` | One-colour stamp, embroidery, engraving, photocopies, over photos |
| `brevo-crest.svg` / `-reverse.svg` | Crest alone: blazer, tie, kit, small spaces |
| `brevo-wordmark.svg` / `-reverse.svg` | BREVO wordmark alone: signs, vans, sleeves, embroidery |
| `brevo-wordmark-plain-o.svg` | Wordmark for letters under 1.5 cm tall (socks, caps, pens), where the star would fill in |
| `brevo-app-icon.svg` | App icon and social profile picture |
| `png/` | Transparent PNG exports (2000 px; app icon 1024 px) |

Colours: Brevo Claret `#6E1F2F`, Old Gold `#C2A15A`, Linen `#F5EEE6`, Ink `#2A1418`.
Wordmark: Cinzel Black (900), with the O drawn as a heavy ring holding the crest's eight-point star.
Always use the supplied artwork; never type the wordmark.
Other fonts: Marcellus (motto, captions in capitals), Cormorant Garamond, Outfit, Noto Nastaliq Urdu (all free Google Fonts).

All lettering in the SVGs is converted to outlines. To regenerate the SVGs (e.g. after a motto change),
download Cinzel (weight 900), Marcellus and Outfit (weight 500) as `Cinzel.ttf`, `Marcellus.ttf` and `Outfit.ttf`, then run
`pip install fonttools && python3 build_logo.py <font-folder>`, then `node export_png.js` for the PNGs.
