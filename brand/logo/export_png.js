// Export every logo SVG in this folder to png/ (longest side 2000 px, transparent; app icon 1024 px).
// Usage: node export_png.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(__dirname).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(__dirname, f), 'utf8');
    const [, w, h] = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/).map(Number);
    const L = f === 'brevo-app-icon.svg' ? 1024 : 2000;
    const k = L / Math.max(w, h), W = Math.round(w * k), H = Math.round(h * k);
    const p = await b.newPage({ viewport: { width: W, height: H } });
    await p.setContent(`<style>*{margin:0}</style><img src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}" style="width:${W}px;height:${H}px;display:block">`);
    await p.screenshot({ path: path.join(__dirname, 'png', f.replace('.svg', '.png')), omitBackground: true });
    await p.close();
    console.log(f, W, H);
  }
  await b.close();
})();
