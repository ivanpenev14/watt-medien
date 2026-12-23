#!/bin/bash
# thumbs_render.sh ORDNER : rendert jede *.html im Ordner als PNG in ihrer eigenen Grösse (Chromium/Playwright).
# Grösse aus dem <svg width= height=> der Seite; *_tiktok.html zusätzlich als JPG.
ORDNER=$(cd "$1" && pwd)
node - "$ORDNER" <<'JS'
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2]; const b = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html')).sort()) {
    const html = fs.readFileSync(path.join(dir, f), 'utf8');
    const m = html.match(/<svg[^>]*width="(\d+)"[^>]*height="(\d+)"/) || [0, 1280, 720];
    const p = await b.newPage({ viewport: { width: +m[1], height: +m[2] }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(dir, f)); await p.waitForTimeout(400);
    const out = path.join(dir, f.replace('.html', '.png'));
    await p.screenshot({ path: out, clip: { x: 0, y: 0, width: +m[1], height: +m[2] } });
    console.log(out, m[1] + 'x' + m[2]); await p.close();
  }
  await b.close();
})();
JS
