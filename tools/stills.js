// Last frames of the block scenes, saved as pictures: assets/img/open/<id>-<lang>.webp for readers without scripts,
// and <id>.webp (no words, in the verdict's colour) for the research index. Run after build.py:  node tools/stills.js
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..'), out = path.join(root, 'assets/img/open'), types = { '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
}).listen(0, async () => {
  fs.mkdirSync(out, { recursive: true });
  const ids = Object.keys(JSON.parse(fs.readFileSync(path.join(root, 'data/open.json'))).studies), b = await chromium.launch(), base = `http://localhost:${srv.address().port}`;
  const jobs = [...ids.flatMap(i => [[`/open/${i}/`, i, 'en'], [`/ko/open/${i}/`, i, 'ko']]), ['/support/', 'support', 'en'], ['/ko/support/', 'support', 'ko'], ['/join/', 'join', 'en'], ['/ko/join/', 'join', 'ko']];
  for (const [url, id, lang] of jobs) {
    const p = await b.newPage({ reducedMotion: 'reduce' }); await p.goto(base + url); await p.evaluate(() => document.fonts.ready);
    const shots = await p.evaluate(({ id, lang }) => {
      const save = (el, ground, bare, swap, k) => {
        const D = JSON.parse(el.dataset.scene), G = Blocks.GROUND[ground], c = document.createElement('canvas'); c.width = 600 * k; c.height = 560 * k;
        const g = c.getContext('2d'), pen = new Blocks.Pen(g, G, swap); pen.g = g; pen.bare = bare; g.scale(k, k); Blocks.scenes[D.id].draw(pen, Blocks.scenes[D.id].dur || 1, D, { flames: 1 });
        if (bare) {  // the index stands every object on one slab: cut the empty margin off
          const px = g.getImageData(0, 0, c.width, c.height).data; let x0 = c.width, y0 = c.height, x1 = 0, y1 = 0;
          for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) if (px[(y * c.width + x) * 4 + 3] > 40) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
          const d = document.createElement('canvas'); d.width = x1 - x0 + 1; d.height = y1 - y0 + 1; d.getContext('2d').drawImage(c, -x0, -y0); return d.toDataURL('image/webp', .85).split(',')[1];
        }
        return c.toDataURL('image/webp', .82).split(',')[1];
      };
      const all = [...document.querySelectorAll('.mo')], r = { [`${id}-${lang}`]: save(all[0], all[0].dataset.ground, false, null, 1.6) };
      if (lang === 'ko' && id !== 'support' && id !== 'join') r[id] = save(all[0], 'paper', true, all[0].dataset.ground === 'red' ? { white: 'red' } : { white: 'blue', coral: 'red' }, 1);
      if (lang === 'ko' && all[1]) r.kiln = save(all[1], 'night', false, null, 1.6);
      return r;
    }, { id, lang });
    for (const n in shots) fs.writeFileSync(path.join(out, n + '.webp'), Buffer.from(shots[n], 'base64'));
    await p.close();
  }
  await b.close(); srv.close();
});
