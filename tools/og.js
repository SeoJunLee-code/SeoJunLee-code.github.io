// Share image (assets/img/og.png, 1200 x 630): the block wall spelling the wordmark, taken from the built home page.
// Run from the site root after build.py, with Playwright available:  node tools/og.js
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..'), types = { '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html', '.svg': 'image/svg+xml', '.js': 'text/javascript' };
const srv = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
}).listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });  // the wall needs WebGL 2
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(`http://localhost:${srv.address().port}/`);
  await p.waitForSelector('html.walled');
  await p.addStyleTag({ content: '.nav,.hint{display:none!important}.intro{animation:none!important}' });
  await p.evaluate(() => { __wall.stop(); for (let i = 0; i < 8; i++) __wall.render(8, .1); });
  await p.waitForTimeout(300);
  await p.evaluate(() => __wall.render(8, .1));
  await p.screenshot({ path: path.join(root, 'assets/img/og.png') });
  await b.close(); srv.close();
});
