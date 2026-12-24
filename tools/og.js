// Share image (assets/img/og.png, 1200 x 630): the wordmark over the strip of twelve verdict colours, taken from the built home page.
// Run from the site root after build.py, with Playwright available:  node tools/og.js
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..'), types = { '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html', '.svg': 'image/svg+xml', '.js': 'text/javascript' };
const srv = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
}).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
  await p.goto(`http://localhost:${srv.address().port}/`);
  await p.addStyleTag({ content: '.nav,.intro-r,.feats,.all,.kiln,.oss,.foot{display:none!important}.hero{min-height:630px!important}.brand{padding-top:26px!important}.intro{padding:18px 32px 24px!important}.lead{font-size:27px!important;max-width:none!important}.strip{min-height:0!important;max-height:none!important}.strip li{flex-grow:1!important}.b-more,.b-cap{display:none!important}.b-title{font-size:21px!important}' });
  await p.waitForTimeout(400);
  await p.screenshot({ path: path.join(root, 'assets/img/og.png') });
  await b.close(); srv.close();
});
