// Block scenes: each published study, the sponsor page and the Kiln are built from the same blocks as the home wall.
// A scene is a pure function of time, so playing, replaying and jumping to a step are one path. The last frame is the
// complete still: it is what reduced motion shows, and tools/stills.js saves it for readers without scripts.
// No copy and no result lives here: words, numbers and series arrive in data-scene, written by tools/openstudies.py.
(function () {
  var GROUND = {
    red: { bg: '#ff4a2e', sh: '#a8200e', line: 'rgba(120,20,5,.16)', text: '#0d0f1e', low: '#e03a20' },
    blue: { bg: '#2a3bff', sh: '#0a12a0', line: 'rgba(5,10,110,.22)', text: '#ffffff', low: '#1a29d6' },
    night: { bg: '#1c0f0b', sh: '#090403', line: 'rgba(0,0,0,.25)', text: '#fff3e0', low: '#0b0504' },
    paper: { bg: '#eceef2', sh: '#b9c0cc', line: 'rgba(0,0,0,0)', text: '#0d0f1e', low: '#d5dae3' }
  };
  var C = { white: ['#ffffff', '#b9c4d0', '#8796a6'], ink: ['#0d0f1e', '#2b3048', '#000000'], coral: ['#ff826c', '#c04a35', '#8e2f1d'], sky: ['#9bd4ff', '#5c9fd0', '#3d7dac'],
    blue: ['#2a3bff', '#1420a8', '#0c1478'], red: ['#ff4a2e', '#b32a14', '#86190a'], brick: ['#d4532c', '#a83a1c', '#5e1d0f'], brick2: ['#c04623', '#96320f', '#541a0c'], brick3: ['#e0643b', '#b34423', '#651f0f'],
    f1: ['#ff5a1f', '#c93a08', '#8e2500'], f2: ['#ff9a2e', '#d06d08', '#a34f00'], f3: ['#ffe2a0', '#e8b85a', '#c98f2c'], stone: ['#3a2018', '#28140e', '#170a06'] };
  var clamp = function (u) { return u < 0 ? 0 : u > 1 ? 1 : u; }, lerp = function (a, b, u) { return a + (b - a) * u; };
  var io = function (u) { return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }, land = function (u) { var c = 1.4; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
  var out = function (u) { return 1 - Math.pow(1 - u, 3); }, fall = function (u) { return u * u; }, lin = function (u) { return u; };
  var P = function (t, a, b, e) { return (e || io)(clamp((t - a) / (b - a))); };
  var LX = .42, LY = .5;  // how far a block's face moves up and left per unit of depth

  // One frame: blocks are collected, sorted, and painted shadows first.
  function Pen(g, G, swap) {
    var L = [], me = this;
    this.G = G;
    this.b = function (x, y, w, h, d, c, o) { o = o || {}; if (w > .4 && h > .4 && (o.a == null || o.a > .01)) L.push({ x: x, y: y, w: w, h: h, d: d, c: C[swap && swap[c] || c] || c, e: o.e || 0, a: o.a == null ? 1 : o.a, t: o.t, tc: o.tc, z: o.z || 0, ns: o.ns, ts: o.ts }); };
    this.flush = function () {
      L.sort(function (p, q) { return p.z - q.z || (p.d + p.e) - (q.d + q.e) || p.y - q.y || p.x - q.x; });
      g.fillStyle = G.sh;
      L.forEach(function (k) {
        if (k.ns) return; var s = k.e * 1.1, m = (k.d + k.e) * 1.5, x = k.x + s, y = k.y + s, n = m - s; g.globalAlpha = k.a; g.beginPath();
        g.moveTo(x, y); g.lineTo(x + k.w, y); g.lineTo(x + k.w + n, y + n); g.lineTo(x + k.w + n, y + k.h + n); g.lineTo(x + n, y + k.h + n); g.lineTo(x, y + k.h); g.closePath(); g.fill();
      });
      L.forEach(function (k) {
        var x = k.x - k.e * LX, y = k.y - k.e * LY, fx = x - k.d * LX, fy = y - k.d * LY; g.globalAlpha = k.a;
        g.fillStyle = k.c[1]; g.beginPath(); g.moveTo(fx + k.w, fy); g.lineTo(x + k.w, y); g.lineTo(x + k.w, y + k.h); g.lineTo(fx + k.w, fy + k.h); g.fill();
        g.fillStyle = k.c[2]; g.beginPath(); g.moveTo(fx, fy + k.h); g.lineTo(fx + k.w, fy + k.h); g.lineTo(x + k.w, y + k.h); g.lineTo(x, y + k.h); g.fill();
        g.fillStyle = k.c[0]; g.fillRect(fx, fy, k.w, k.h);
        if (k.t && !me.bare) { g.fillStyle = k.tc || '#0d0f1e'; g.font = '850 ' + (k.ts || k.h * .56) + 'px Wanted,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(k.t, fx + k.w / 2, fy + k.h * .53); }
      });
      g.globalAlpha = 1; L = [];
    };
    this.hole = function (x, y, w, h, a) { if (a === 0) return; g.globalAlpha = a == null ? 1 : a; g.fillStyle = G.sh; g.fillRect(x, y, w, h); g.fillStyle = G.low; g.fillRect(x + w * .14, y + h * .14, w * .86, h * .86); g.globalAlpha = 1; };
    this.t = function (s, x, y, o) {
      o = o || {}; if (me.bare || !s || o.a != null && o.a <= .01) return; g.globalAlpha = o.a == null ? 1 : o.a; g.fillStyle = o.c || G.text; g.textAlign = o.al || 'left'; g.textBaseline = 'alphabetic';
      g.font = (o.n ? '900 ' : (o.w || 700) + ' ') + (o.s || 22) + 'px ' + (o.n ? 'Anybody,' : '') + 'Wanted,sans-serif'; try { g.fontStretch = o.n ? 'semi-condensed' : 'normal'; } catch (e) {}
      if (o.halo) { g.strokeStyle = G.bg; g.lineWidth = 9; g.lineJoin = 'round'; g.strokeText(s, x, y); }
      g.fillText(s, x, y); g.globalAlpha = 1;
    };
    this.line = function (x1, y1, x2, y2, c, w, dash, a) { if (a === 0) return; g.globalAlpha = a == null ? 1 : a; g.strokeStyle = c; g.lineWidth = w; g.setLineDash(dash || []); g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); g.setLineDash([]); g.globalAlpha = 1; };
    this.box = function (x, y, w, h, c, lw, a, dash) { if (a === 0) return; g.globalAlpha = a == null ? 1 : a; g.strokeStyle = c; g.lineWidth = lw; g.setLineDash(dash || []); g.strokeRect(x, y, w, h); g.setLineDash([]); g.globalAlpha = 1; };
    // a small framed word: marks a mechanism demonstration as an example
    this.tag = function (s, a, x) { if (me.bare || !s || a <= .01) return; g.font = '800 20px Wanted,sans-serif'; var w = g.measureText(s).width; x = x == null ? 20 : x < 0 ? 580 - w : x; me.box(x, 6, w + 20, 32, G.text, 2.5, a); me.t(s, x + 10, 29, { s: 20, w: 800, a: a }); };
  }

  var S = {};
  // 1. The vote: wrong answers that pile up win; spread out, they lose.
  S.h1 = { dur: 16, beats: [0, 4.4, 7.6, 11.4], draw: function (p, t, D) {
    var X = [58, 208, 358, 480], who = [0, 1, 0, 1, 1, 1, 1, 2, 3, 1, 1, 1, 0, 0, 1, 0], n = [0, 0, 0, 0], m = [0, 0, 0, 0], end = P(t, 11.4, 12.6), wi = 0, L = D.labels, a = 1 - end;
    if (end < 1) {
      var spread = P(t, 7.8, 9.6), pick = P(t, 4.5, 5.1, land), mv = P(t, 9.6, 10.3);
      who.forEach(function (w, i) {
        var r = n[w]++, to = w, tr = r; if (w) { to = 1 + wi % 3; tr = m[to]++; wi++; }
        var u = P(t, .25 * i, .25 * i + .7, land), s = 44, y = 446 - r * 46, x = X[w] + 6, up = w ? Math.sin(Math.PI * spread) * 60 : 0;
        x = lerp(x, X[to] + 6, spread); y = lerp(y, 446 - tr * 46, spread); y = lerp(-90, y, u);
        var jut = w === 1 ? pick * (1 - spread) : w === 0 ? mv : 0;
        if (t > .25 * i) p.b(lerp(x, 60, end), lerp(y, 300, end), s * (1 - end * .8), s * (1 - end * .8), 16 + jut * 34, w ? 'ink' : 'white', { e: up, a: a });
      });
      p.flush();
      for (var c = 0; c < 4; c++) p.t(c ? L.wrong : L.right, X[c] + 28, 544, { al: 'center', a: a * P(t, .2, .8), w: 800, c: c ? null : '#fff' });
      if (t > 4.5) { var fx = lerp(X[1], X[0], mv), h = lerp(9, 5, mv) * 46 + 26; p.box(fx - 26, 494 - h - 14, 92, h + 20, '#fff', 6, a * clamp(pick)); p.t(L.pick, fx + 20, 494 - h - 28, { al: 'center', a: a * clamp(pick), w: 850, s: 24, halo: 1 }); }
      p.tag(spread > .3 ? L.whatif : L.example, a);
    }
    if (end > 0) [[36, D.v.bf15, L.m15, D.s.bf15], [334, D.v.bf3, L.m3, D.s.bf3]].forEach(function (q, j) {
      var bad = Math.round(q[1] * 100);
      for (var k = 0; k < 100; k++) {
        var u = P(t, 11.7 + k * .009 + j * .3, 12.2 + k * .009 + j * .3, land), v = k < bad ? P(t, 13.4 + k * .03 + j * .3, 14 + k * .03 + j * .3, land) : 0, s = 21;
        if (u > 0) p.b(q[0] + (k % 10) * 25, 462 - (k / 10 | 0) * 25 + (1 - u) * 30, s, s, 9 + v * 40, v > .4 ? 'ink' : 'white', { a: clamp(u * 5) });
      }
      p.flush(); p.t(q[2], q[0], 92, { a: end, w: 800, s: 26 }); p.t(q[3], q[0] - 2, 184, { a: P(t, 13.4, 14), n: 1, s: 84, c: j ? null : '#fff' });
    });
  } };

  // 2. The budget: the library spills to files, the language turns good programs away, and the price is time.
  S['new-language'] = { dur: 15.5, beats: [0, 4.8, 7.8, 11], draw: function (p, t, D) {
    var L = D.labels, a = 1 - P(t, 7.4, 7.9), N = 22, cap = 12, i, k;
    if (a > 0) {
      p.box(40, 96, 270, 206, p.G.text, 6, a); p.t(L.limit, 40, 80, { a: a, w: 850, s: 26 }); p.t(L.files, 40, 508, { a: a * P(t, 2, 2.6), w: 800, s: 24 });
      for (i = 0; i < N; i++) {
        var ta = .15 + i * .2, u = P(t, ta, ta + .5, out), sl = i % cap, go = i + cap < N ? P(t, .15 + (i + cap) * .2 - .15, .15 + (i + cap) * .2 + .45) : 0;
        var x = 54 + (sl % 4) * 62, y = 108 + (sl / 4 | 0) * 62; x = lerp(-110, x, u);
        if (u > 0) p.b(lerp(x, 40 + (i % 10) * 30, go), lerp(y, 440, go), lerp(50, 26, go), lerp(50, 26, go), 14, go > .5 ? 'ink' : 'white', { a: a, e: Math.sin(Math.PI * go) * 40 });
      }
      p.flush();
      for (k = 0; k < D.v.runs; k++) { u = P(t, 4.9 + k * .02, 5.3 + k * .02, land); if (u > 0) p.b(392 + (k % 8) * 24, 100 + (k / 8 | 0) * 24, 20, 20, 10 * u, 'white', { a: a * clamp(u * 5) }); }
      p.flush(); p.t(L.runs, 392, 80, { a: a * P(t, 4.8, 5.2), w: 850, s: 26 }); p.t(L.ok, 392, 380, { a: a * P(t, 6.3, 6.8), w: 750 });
      p.tag('', 0);
    }
    a = P(t, 7.8, 8.2) * (1 - P(t, 10.7, 11.1));
    if (a > 0) {
      var gate = P(t, 7.8, 8.5, land);
      for (k = 0; k < 5; k++) { var q = P(t, 8.3 + k * .28, 8.9 + k * .28, lin), back = k === 2 ? 0 : P(t, 8.9 + k * .28, 9.5 + k * .28, out), hit = k === 2 ? P(t, 8.9 + k * .28, 9.7 + k * .28, out) : 0;
        p.b(lerp(-80, 236, q) - back * (150 - k % 2 * 40) + hit * 230, 120 + k * 78, 54, 54, 16, k === 2 ? 'white' : 'white', { a: a, e: k === 2 ? 0 : Math.sin(Math.PI * back) * 26 }); }
      p.b(330, lerp(-500, 84, gate), 44, 424, 40, 'ink', { a: a, z: 1 }); p.flush();
      p.t(L.good, 20, 84, { a: a, w: 800, s: 24 }); p.t(L.lang, 400, 84, { a: a, w: 850, s: 28 }); p.tag(L.example, a);
    }
    a = P(t, 11, 11.5);
    if (a > 0) {
      var U = 360, go2 = clamp((t - 11.6) / 2.6) * D.v.hi, sl2 = U / 10;
      [[D.labels.rust, 150, 1, 'white', '1'], [D.labels.lib, 350, D.v.lo, 'ink', D.s.slow]].forEach(function (r) {
        for (k = 0; k < Math.round(r[2] * 10); k++) { u = clamp((go2 - k / 10) * 10); if (u > 0) p.b(26 + k * sl2, r[1], (sl2 - 3) * u, 84, 26, r[3], { a: a }); }
        p.flush(); p.t(r[0], 14, r[1] - 32, { a: a, w: 800, s: 25 }); p.t(r[4], 588, r[1] - 32, { a: a * P(t, r[2] > 1 ? 14 : 13.2, r[2] > 1 ? 14.4 : 13.6), al: 'right', n: 1, s: 40 });
      });
      p.box(26 + D.v.lo * U - 9, 350 - 13, (D.v.hi - D.v.lo) * U - 4, 84, '#fff', 5, P(t, 14.1, 14.6), [9, 7]);
      p.t(L.stop, 14, 512, { a: P(t, 14.3, 14.9), w: 850, s: 30, c: '#fff' });
    }
  } };

  // 3. The invented concept: read a word as a position on a dial.
  S['concept-engine'] = { dur: 21, beats: [0, 4.6, 9, 13.2, 17.4], draw: function (p, t, D) {
    var L = D.labels, a = 1 - P(t, 4.3, 4.8), i, word = function (w, x, y, s, al, c, hot, d) { for (var i = 0; i < w.length; i++) p.b(x + i * (s + 6), y, s, s, d || 12, hot === i ? 'coral' : c || 'white', { a: al, t: w[i] }); };
    if (a > 0) {
      p.t(L.rule, 20, 60, { a: a, w: 850, s: 26 });
      var q = P(t, 1, 1.6, land); word('bbabb', 34, 92, 50, a * clamp(q)); p.t('=', 335, 134, { a: a * q, s: 48, w: 900 }); word('a', 392, 92, 50, a * clamp(q));
      q = P(t, 1.5, 2.1, land); word('aaa', 34, 180, 50, a * clamp(q)); p.t('=', 223, 222, { a: a * q, s: 48, w: 900 }); word('aa', 280, 180, 50, a * clamp(q));
      q = P(t, 2.5, 3.1, land); p.t(L.ask, 20, 346, { a: a * q, w: 850, s: 26 }); word('ba', 34, 380, 58, a * clamp(q)); p.t('?', 178, 432, { a: a * q, s: 60, w: 950, c: C.coral[0] }); word('bbbbba', 226, 380, 54, a * clamp(q)); p.flush();
    }
    a = P(t, 4.6, 5.2) * (1 - P(t, 17.2, 17.8));
    var cx = 300, cy = 296, R = 176, pos = function (k) { var th = (k * 45 - 90) * Math.PI / 180; return [cx + R * Math.cos(th), cy + R * Math.sin(th)]; };
    var walk = function (w, t0, dt, c, al, off) {  // b: one step round; the first a: the mirror n -> 6 - n
      var n = 0, x = pos(0), i, u, m; for (i = 0; i < w.length; i++) { u = P(t, t0 + i * dt, t0 + (i + .8) * dt); m = w[i] === 'b' ? n + 1 : (6 - n + 8) % 8; if (u <= 0) break;
        if (w[i] === 'b') x = pos(n + u); else { var A = pos(n), B = pos(m); x = [lerp(A[0], B[0], u), lerp(A[1], B[1], u)]; } if (u < 1) { if (w[i] === 'a') p.e = Math.sin(Math.PI * u) * 50; break; } n = m % 8; x = pos(n); }
      p.b(x[0] - 21 + off, x[1] - 21 + off, 42, 42, 26, c, { a: al, e: p.e || 0, z: 1 }); p.e = 0; return i; };
    if (a > 0) {
      for (i = 0; i < 8; i++) { var s = pos(i); q = P(t, 4.8 + i * .08, 5.2 + i * .08, land); p.hole(s[0] - 30, s[1] - 30, 60, 60, a * clamp(q)); }
      var mir = P(t, 6.6, 7) * (1 - P(t, 12.9, 13.3)), m1 = pos(3), m2 = pos(7); p.line(lerp(cx, m1[0], 1.3), lerp(cy, m1[1], 1.3), lerp(cx, m2[0], 1.3), lerp(cy, m2[1], 1.3), C.sky[0], 5, [12, 10], a * mir);
      if (t < 9) { walk('ba', 5.7, 1.2, 'white', a * P(t, 5, 5.4), 0); p.flush(); p.t(L.b, 300, 280, { al: 'center', a: a * P(t, 5.4, 5.8) * (1 - P(t, 6.7, 6.9)), w: 800, s: 25, halo: 1 }); p.t(L.a, 300, 280, { al: 'center', a: a * P(t, 6.9, 7.1), w: 800, s: 25, halo: 1 }); }
      else if (t < 13.2) { var z = P(t, 9, 9.3), h1 = walk('bbabb', 9.5, .5, 'white', a * z, -7), h2 = walk('a', 10.8, .7, 'coral', a * z, 9); word('bbabb', 176, 240, 40, a * z, 'white', h1 < 5 ? h1 : -1, 8); word('a', 176, 306, 40, a * z, 'coral', -1, 8); p.flush(); p.t(L.same, 232, 336, { a: a * P(t, 12, 12.4), w: 850, s: 25 }); }
      else { z = P(t, 13.2, 13.5); var A = pos(5), B = pos(1); p.line(A[0], A[1], B[0], B[1], C.coral[0], 7, null, a * P(t, 16, 16.4, out)); walk('ba', 13.8, .6, 'white', a * z, 0); walk('bbbbba', 13.8, .32, 'coral', a * z, 0); word('ba', 172, 226, 36, a * z * (1 - .0), 'white', -1, 8); word('bbbbba', 172, 330, 36, a * z, 'coral', -1, 8); p.flush(); p.t(L.diff, 300, 306, { al: 'center', a: a * P(t, 16.2, 16.6), w: 900, s: 30, halo: 1 }); }
    }
    a = P(t, 17.4, 18);
    if (a > 0) {
      for (i = 0; i < D.v.all; i++) { var ok = i < D.v.won; u = ok ? P(t, 17.9 + i * .009, 18.4 + i * .009, land) : 0; p.b(16 + (i % 24) * 24, 180 + (i / 24 | 0) * 27, 20, 23, ok ? 4 + 18 * u : 3, ok && u > .15 ? 'white' : ['#1a29d6', '#121da6', '#0c1486'], { a: a, ns: !(ok && u > .15) }); }
      p.flush(); p.t(D.s.won, 10, 124, { a: P(t, 18.6, 19.2), n: 1, s: 116 }); p.t(L.of, 590, 124, { al: 'right', a: a, w: 800, s: 26 });
    }
    var u;
  } };

  // 4. Weights on the chip: no hauling, then the gain against ever stronger rivals.
  S['rom-weights'] = { dur: 18, beats: [0, 5, 8.6, 14.4], draw: function (p, t, D) {
    var L = D.labels, a = 1 - P(t, 8.2, 8.8), i, u, st = P(t, 5.2, 6.4);
    if (a > 0) {
      p.b(34, 110, 292, 292, 14, ['#1322b4', '#0c1688', '#080f66'], { a: a }); p.flush();
      p.t(L.chip, 30, 82, { a: a, w: 850, s: 26 }); p.t(L.mem, 590, 82, { al: 'right', a: a * (1 - st), w: 850, s: 26 });
      p.line(330, 250, 452, 250, '#fff', 5, [4, 9], a * (1 - st));
      for (i = 0; i < 16; i++) {
        var cx = 46 + (i % 4) * 69, cy = 118 + (i / 4 | 0) * 69, away = i % 2, x = cx, y = cy, e = 0, c = 'white', d = 14;
        if (away) { var k = i >> 1, mx = 462 + (k % 2) * 62, my = 118 + (k / 2 | 0) * 69, ph = ((t * .62 + k / 8) % 1), trip = Math.min(1, Math.max(0, Math.sin(ph * Math.PI * 2) * 1.6)); trip = Math.max(trip, st); x = lerp(mx, cx, trip); y = lerp(my, cy, trip); e = Math.sin(Math.PI * trip) * 24; if (trip > .05 && trip < .95 && st < .1) c = 'coral'; if (st < .9) p.hole(cx, cy, 50, 50, a * (1 - st)); }
        var row = i / 4 | 0, lit = t > 6.5 && ((t - 6.5) * 2.6 | 0) % 5 === row; d = lerp(14, 3, P(t, 6, 6.5)); if (lit) c = 'sky';
        p.b(x, y, 50, 50, d, c, { a: a, e: e });
      }
      p.flush();
      u = P(t, 6.6, 7.2, land); if (u > 0) { p.b(462, 110 + 292 * (1 - P(t, 6.6, 8)), 60, 292 * P(t, 6.6, 8) + .1, 22, 'sky', { a: a }); p.flush(); p.t(L.sum, 590, 82, { al: 'right', a: a * u, w: 850, s: 26 }); }
      p.tag('', 0); p.t(L.sketch, 30, 470, { a: a, w: 700 });
    }
    a = P(t, 8.6, 9.1);
    if (a > 0) {
      var X = function (v) { return 24 + v / 11 * 556; }, R = D.rows, done = P(t, 14.4, 15);
      for (i = R.length - 1; i >= 0; i--) {
        var n = R.length - 1 - i, t0 = 9 + n * .7, y0 = 82 + i * 68; u = P(t, t0, t0 + .7); if (u <= 0) continue;
        var from = i < R.length - 1 ? R[i + 1].a : [0, 0], l = lerp(from[0], R[i].a[0], u), h = lerp(from[1], R[i].a[1], u), hot = i === 0 && done > .3;
        p.b(X(l), y0, X(h) - X(l), 22, 16, hot ? 'coral' : 'white', { a: a, z: n });
        var cu = P(t, 14.6 + n * .08, 15.2 + n * .08); if (cu > 0) p.b(X(R[i].b[0]), y0 + 28, (X(R[i].b[1]) - X(R[i].b[0])) * cu, 8, 5, 'sky', { a: a, z: n });
      }
      p.flush();
      for (i = 0; i < R.length; i++) p.t(L.rivals[i], Math.max(X(D.v.goal) + 14, X(R[i].a[0]) - 6), 82 + i * 68 - 14, { a: a * P(t, 9 + (R.length - 1 - i) * .7, 9.4 + (R.length - 1 - i) * .7), w: i ? 650 : 850, s: 22 });
      p.line(X(D.v.goal), 4, X(D.v.goal), 548, C.coral[0], 6, null, a * P(t, 8.8, 9.2)); p.t(L.goal, X(D.v.goal) + 14, 26, { a: a, w: 900, s: 24, c: C.coral[0] });
    }
  } };

  // 5. Packing: the same five jobs by both rules (placements computed with the two formulas of sim.cpp), then the real count.
  S['ai-found-algorithms'] = { dur: 17, beats: [0, 4.6, 8, 11], draw: function (p, t, D) {
    var J = [[7, 7], [7, 7], [4, 6], [3, 3], [6, 4]], L = D.labels, a = 1 - P(t, 10.7, 11.2), X = [26, 170, 314, 458], M = 128, un = 12.4, i, k;
    if (a > 0) {
      [[L.hand, [0, 1, 2, 0, 2], 76, .3, 3], [L.ai, [0, 1, 2, 2, 3], 346, 4.7, 4]].forEach(function (r, j) {
        var used = [[0, 0], [0, 0], [0, 0], [0, 0]], tt = r[3];
        for (i = 0; i < 4; i++) { var open = i < 3 ? P(t, tt - .3 + i * .1, tt + .2 + i * .1, land) : j ? P(t, 9.5, 10, land) : 0; if (open > 0) p.b(X[i], r[2], M, M, 6, i === 3 ? 'ink' : ['#b52a14', '#8d1d0b', '#6d1507'], { a: a * clamp(open), e: 0 }); }
        p.flush();
        J.forEach(function (w, i) {
          var m = r[1][i], s = tt + .4 + i * .7, last = j && i === 4, x, y, u, e; if (last) s = 9.8;
          x = X[m] + used[m][0] * un + 2; y = r[2] + M - (used[m][1] + w[1]) * un - 2; used[m][0] += w[0]; used[m][1] += w[1];
          u = P(t, s, s + .6, land); e = (1 - P(t, s, s + .6)) * 90;
          if (last && t > 8.1 && t < 9.8) { var q = P(t, 8.1, 8.8), sh = Math.sin((t - 8.8) * 34) * 7 * (t > 8.8 && t < 9.3 ? 1 : 0); p.b(X[2] + 46 + sh, r[2] + 40, w[0] * un - 3, w[1] * un - 3, 14, 'ink', { a: a * q, e: 46, z: 2 }); }
          if (t > s) p.b(x, y, w[0] * un - 3, w[1] * un - 3, 16, 'white', { a: a * clamp(u * 5), e: e });
        });
        p.flush(); p.t(r[0], 20, r[2] - 18, { a: a * P(t, tt - .3, tt + .2), w: 850, s: 26 });
      });
      p.t(L.more, 458, 326, { a: a * P(t, 9.9, 10.3), w: 850, s: 23, c: '#fff' }); p.tag(L.example, a, -1);
    }
    a = P(t, 11, 11.5);
    if (a > 0) {
      var per = D.v.per, base = Math.round(D.v.hand / per);
      ['hand', 'ff', 'ai'].forEach(function (key, j) {
        var n = Math.round(D.v[key] / per), x = 24 + j * 200, u, top = Math.ceil(n / 6);
        for (k = 0; k < n; k++) { u = P(t, 11.4 + k * .025, 11.9 + k * .025, land); if (u > 0) p.b(x + (k % 6) * 26, 478 - (k / 6 | 0) * 26 - (1 - u) * 60, 23, 23, k >= base ? 34 : 14, k >= base ? 'ink' : 'white', { a: clamp(u * 5) }); }
        p.flush(); p.t(D.s[key], x - 8, 478 - top * 26 - 8, { a: P(t, 12.4 + n * .02, 12.9 + n * .02), n: 1, s: 42, c: j === 2 ? '#fff' : null }); p.t(L.names[j], x - 4, 538, { a: a, w: 800, s: 21 });
      });
    }
  } };

  // 6. Repeats: many answers settle early; only a perfect chooser could stop there.
  S['recurrent-depth'] = { dur: 17, beats: [0, 5, 8.6, 13], draw: function (p, t, D) {
    var L = D.labels, W = ['AAAAAAAA', 'BAAAAAAA', 'CBBAAAAA', 'CBBDDBCA'], stop = [1, 2, 4, 8], a = 1 - P(t, 8.2, 8.8), i, k, u;
    if (a > 0) {
      for (i = 0; i < 4; i++) for (k = 0; k < 8; k++) {
        var x = 26 + k * 70, y = 84 + i * 108, gone = k >= stop[i] ? P(t, 5.4 + (k + i) * .12, 6.5 + (k + i) * .12, fall) : 0; p.hole(x, y, 54, 54, a); u = P(t, .5 + k * .5, .9 + k * .5, land);
        if (u > 0 && gone < 1) p.b(x + 2, y + 2 + gone * 560, 50, 50, 18 * u, W[i][k] === 'A' ? 'white' : 'sky', { a: a * clamp(u * 5), t: W[i][k], e: gone > 0 ? 30 : 0, z: gone > 0 ? 1 : 0 });
      }
      p.flush(); p.tag(L.example, a, -1); p.t(L.steps, 22, 40, { a: a, w: 850, s: 26 }); p.t(L.right, 22, 536, { a: a, w: 700, s: 21 });
    }
    a = P(t, 8.6, 9.1);
    if (a > 0) {
      var full = D.v.fix8, keep = full * (1 - D.v.cut / 100), H = 46;
      [[24, full, L.names[0], '', 9, 'white'], [220, keep, L.names[1], '−' + D.s.cut, 9.6, 'white'], [416, D.v.fix4, L.names[2], '−' + D.s.half, 13.2, 'sky']].forEach(function (r, j) {
        var al = j === 2 ? P(t, 13, 13.4) : a;
        for (k = 0; k < full; k++) p.box(r[0] + 2, 470 - (k + 1) * H + 4, 150, H - 6, '#0a12a0', 3, al);
        for (k = 0; k < Math.ceil(r[1]); k++) { var f = Math.min(1, r[1] - k); u = P(t, r[4] + k * .16, r[4] + .5 + k * .16, land); if (u > 0) p.b(r[0], 470 - k * H - (H - 5) * f - 4 - (1 - u) * 80, 154, (H - 5) * f, 34, r[5], { a: al * clamp(u * 5), z: k }); }
        p.flush(); p.t(r[2], r[0] - 4, 520, { a: al, w: 800, s: 21 }); p.t(r[3], r[0] - 12, 470 - Math.ceil(r[1]) * H - 26, { a: P(t, r[4] + 1.3, r[4] + 1.8), n: 1, s: 50, halo: 1 });
      });
      var gy = 470 - full * (1 - D.v.bar / 100) * H - 2; p.line(196, gy, 396, gy, C.coral[0], 5, [10, 7], P(t, 11, 11.5)); p.t(L.bar, 394, gy + 24, { al: 'right', a: 0 });
      p.t(L.drop, 412, 552, { a: P(t, 14.6, 15), w: 700, s: 20 });
    }
  } };

  // 7. Sponsors: thirty blocks make the question mark, vote, and leave the real count behind.
  var Q = ['.XXXXX.', 'XX...XX', 'XX...XX', '.....XX', '...XXX.', '..XXX..', '..XXX..', '.......', '..XXX..', '..XXX..'], cells = [];
  Q.forEach(function (r, y) { for (var x = 0; x < 7; x++) if (r[x] === 'X') cells.push([x, y]); }); cells.reverse();
  S.support = { dur: 14, beats: [0, 5, 9.4], draw: function (p, t, D) {
    var L = D.labels, z = 54, x0 = 112, y0 = 16, votes = [14, 9, 7], V = P(t, 5.2, 6.6), back = P(t, 9.4, 10.8), v = V * (1 - back), off = P(t, 11.6, 12.4), n = 0;
    var c; cells.forEach(function (c, i) {
      var x = x0 + c[0] * z, y = y0 + c[1] * z, u = P(t, .5 + (i ? .5 + i * .11 : 0), 1.1 + (i ? .5 + i * .11 : 0), land), col = i < votes[0] ? 0 : i < votes[0] + votes[1] ? 1 : 2, r = i - (col === 0 ? 0 : col === 1 ? votes[0] : votes[0] + votes[1]);
      p.hole(x, y, z - 4, z - 4, 1 - v);
      var vx = 46 + col * 190 + (r % 3) * 50, vy = 430 - (r / 3 | 0) * 50, real = i < D.v.people, al = real ? 1 : 1 - off;
      if (u > 0 && al > 0) p.b(lerp(x + 2, vx, v) - (real ? 0 : 0), lerp(y + 2, vy, v) - (1 - u) * 160, lerp(z - 8, 45, v), lerp(z - 8, 45, v), 22 + (col === 0 ? P(t, 7.4, 8) * (1 - back) * 40 : 0) + off * (real ? 0 : 50), col === 0 && t > 7.4 && back < .5 ? 'coral' : 'white', { a: al * clamp(u * 5), e: Math.sin(Math.PI * V) * 40 * (1 - V) });
      if (real) n++;
    });
    p.flush();
    if (D.v.people < cells.length) { c = cells[D.v.people]; p.box(x0 + c[0] * z + 5, y0 + c[1] * z + 5, z - 14, z - 14, '#fff', 4, off, [9, 7]); }
    for (c = 0; c < 3; c++) p.t(L.cand[c], 42 + c * 190, 524, { a: v, w: 850, s: 25 });
    p.tag(L.example, P(t, .4, .8) * (1 - off), 0);
  } };

  // Helpers: three machines run the same experiment; equal results stack up white, the odd one stays coral.
  S.join = { dur: 11, beats: [0, 4.2, 7.4], draw: function (p, t, D) {
    var X = [40, 222, 404], W = 156, i, r, c, L = D.labels.dev, g = p.g;
    for (r = 0; r < 3; r++) for (c = 0; c < 3; c++) p.hole(X[c], 206 - r * 74, W - 8, 66, 1);
    // phone, computer, graphics card
    p.b(X[0] + 46, 366, 62, 116, 20, 'ink'); p.b(X[1] + 8, 366, 138, 92, 20, 'ink'); p.b(X[1] - 4, 464, 162, 18, 24, 'white'); p.b(X[2], 388, 156, 94, 30, 'ink'); p.flush();
    for (r = 0; r < 3; r++) for (c = 0; c < 3; c++) {
      var s = .7 + r * 2.9 + c * .22, u = P(t, s + .7, s + 1.7, land), odd = r === 2 && c === 1, w = lerp(40, W - 14, u), h = lerp(40, 60, u);
      if (t > s) p.b(lerp(X[c] + 57, X[c] + 3, u), lerp(400, 209 - r * 74, u) - Math.sin(Math.PI * clamp((t - s - .7) / 1)) * 30, w, h, 20 + (odd ? P(t, 9.2, 9.9, land) * 26 : 0), odd ? 'coral' : 'white', { a: clamp((t - s) * 4), z: 5 });
    }
    p.flush();
    var spin = Math.min(t, 7.6) * 3.2, busy = function (c) { for (var r = 0; r < 3; r++) { var s = .7 + r * 2.9 + c * .22; if (t > s - .7 && t < s + .7) return 1; } return 0; };
    g.fillStyle = busy(0) ? '#9bd4ff' : '#2b3048'; g.fillRect(X[0] + 41, 361, 40, 76); g.fillStyle = busy(1) ? '#9bd4ff' : '#2b3048'; g.fillRect(X[1] + 5, 363, 114, 68);
    for (i = 0; i < 2; i++) { var fx = X[2] + 24 + i * 72, fy = 412; g.fillStyle = busy(2) ? '#9bd4ff' : '#2b3048'; g.beginPath(); g.arc(fx, fy, 29, 0, 7); g.fill(); for (c = 0; c < 4; c++) p.line(fx, fy, fx + Math.cos(spin + c * Math.PI / 2) * 25, fy + Math.sin(spin + c * Math.PI / 2) * 25, '#0d0f1e', 7); }
    for (i = 0; i < 3; i++) p.t(L[i], X[i] + W / 2, 530, { al: 'center', w: 850, s: 26 });
    p.tag(D.labels.example, P(t, .2, .6), 0);
  } };

  // 8. The kiln: a hundred holes round the mouth, one lit per sponsor; flames are blocks too. It runs in a loop.
  var bricks = [], mouth = function (c, r) { return c >= 3 && c < 11 && r >= 5; };
  for (var r = 9; r >= 0; r--) for (var c = 0; c < 14; c++) if (!mouth(c, r)) bricks.push([c, r]);
  S.kiln = { loop: true, draw: function (p, t, D, M) {
    var w = 42, h = 41, x0 = 8, y0 = 126, n = M.flames || 0, i, k, big = 1 + .13 * Math.log2(n + 1), sway = function (a, b, c) { return Math.sin(t * a + b) * c; };
    for (i = 0; i < 4; i++) for (k = 0; k < 2; k++) p.b(x0 + (5 + i) * w, 40 + k * h, w - 3, h - 3, 18, 'brick2');
    for (i = 0; i < 5; i++) { var q = ((t * .16 + i / 5) % 1), s = 10 + q * 16; p.b(x0 + 6.6 * w + Math.sin(q * 7 + i) * 16, 36 - q * 100, s, s, 6, ['#4a2a20', '#3a2018', '#2a1610'], { a: (1 - q) * .8, ns: 1 }); }
    p.flush();
    p.b(x0 - 8, y0 + 10 * h, 14 * w + 14, 18, 26, 'stone'); p.flush();
    var g = p.g; g.fillStyle = '#0b0504'; g.fillRect(x0 + 3 * w - 3, y0 + 5 * h - 3, 8 * w + 3, 5 * h + 1);
    var cw = 21, cols = 14, base = y0 + 10 * h - cw - 2;
    for (i = 0; i < cols; i++) {
      var f = 1 - Math.pow(Math.abs(i - 6.5) / 7.4, 2), H = Math.min(8.6, Math.max(1, (4.6 * f + sway(5.1, i * 1.7, .8) + sway(8.3, i * 2.9, .6)) * big));
      for (k = 0; k < H; k++) { var v = (k + .5) / H * (1.25 - .25 * f); p.b(x0 + 3.5 * w + i * cw, base - k * cw, cw - 2, cw - 2, 8 + 10 * f, v > .72 ? 'f1' : v > .38 ? 'f2' : 'f3', { ns: 1, z: k }); }
    }
    (M.fly || []).forEach(function (m) { var u = clamp((t - m.t) / .7); if (u < 1) { var x = lerp(560, 300, u), y = lerp(560, base - 40, u) - Math.sin(Math.PI * u) * 170; p.b(x, y, 26, 26, 16, 'f1', { z: 90, ns: 1 }); p.b(x + 5, y + 8, 15, 15, 18, 'f3', { z: 91, ns: 1 }); } });
    p.flush();
    var seen = M.lit == null ? D.v.people : M.lit;
    bricks.forEach(function (q, i) { p.b(x0 + q[0] * w, y0 + q[1] * h, w - 3, h - 3, 12, ['brick', 'brick2', 'brick3'][(q[0] * 7 + q[1] * 5) % 3], { ns: 1 }); }); p.flush();
    bricks.forEach(function (q, i) { var x = x0 + q[0] * w + 7, y = y0 + q[1] * h + 7; g.fillStyle = i < seen ? '#ffb347' : '#2a0f08'; g.fillRect(x, y, 14, 14); if (i < seen) { g.globalAlpha = .28; g.fillRect(x - 6, y - 6, 26, 26); g.globalAlpha = 1; } });
    // the next free place glows faintly
    if (seen < bricks.length) { q = bricks[seen]; p.box(x0 + q[0] * w + 4, y0 + q[1] * h + 4, 20, 20, '#ffb347', 3, .55 + sway(3, 0, .35), [5, 4]); }
  } };

  window.Blocks = { scenes: S, Pen: Pen, GROUND: GROUND };

  var still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  document.querySelectorAll('[data-scene]').forEach(function (fig) {
    if (!fig.dataset.ground) return;  // the Kiln player's thumbnails use the same attribute
    var D = JSON.parse(fig.dataset.scene), sc = S[D.id], G = GROUND[fig.dataset.ground], host = fig.closest('[data-stagehost]') || fig, cv = document.createElement('canvas'), g = cv.getContext('2d'), pen = new Pen(g, G);
    pen.g = g; cv.className = 'blocks'; cv.setAttribute('aria-hidden', 'true'); host.prepend(cv);
    var t = still && !sc.loop ? sc.dur : 0, on = false, play = !still, last = 0, raf = 0, dpr, M = { flames: 1, fly: [] }, steps = host.querySelectorAll('.beats button'), pp = host.querySelector('.pp'), touched = false;
    function draw() {
      var a = host.getBoundingClientRect(), b = fig.getBoundingClientRect(), k = Math.min(b.width / 600, b.height / 560), ox = b.left - a.left + (b.width - 600 * k) / 2, oy = b.top - a.top + (b.height - 560 * k) / 2;
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, a.width, a.height); g.strokeStyle = G.line; g.lineWidth = 1; g.beginPath();
      var st = Math.max(18, 26 * k), x, y; for (x = ox % st; x < a.width; x += st) { g.moveTo(x, 0); g.lineTo(x, a.height); } for (y = oy % st; y < a.height; y += st) { g.moveTo(0, y); g.lineTo(a.width, y); } g.stroke();
      g.setTransform(dpr * k, 0, 0, dpr * k, ox * dpr, oy * dpr); sc.draw(pen, t, D, M);
      if (steps.length) { var i = 0; while (i + 1 < sc.beats.length && t >= sc.beats[i + 1]) i++; steps.forEach(function (s, j) { var from = sc.beats[j], to = sc.beats[j + 1] || sc.dur; s.style.setProperty('--p', clamp((t - from) / (to - from))); if (j === i && !still) s.setAttribute('aria-current', 'step'); else s.removeAttribute('aria-current'); }); }
    }
    function size() { dpr = Math.min(2, devicePixelRatio || 1); var a = host.getBoundingClientRect(); cv.width = a.width * dpr; cv.height = a.height * dpr; draw(); }
    function tick(now) { raf = 0; if (!on || !play || document.hidden) return; t += Math.min(.05, (now - last) / 1000); last = now; if (!sc.loop && t >= sc.dur) { t = sc.dur; play = false; } draw(); label(); if (play) raf = requestAnimationFrame(tick); }
    function go() { if (on && play && !raf) { last = performance.now(); raf = requestAnimationFrame(tick); } }
    function label() { if (pp) { var s = play ? 'pause' : t >= sc.dur ? 'again' : 'play'; if (pp.dataset.s !== s) { pp.dataset.s = s; pp.textContent = pp.dataset[s]; } } }
    if (pp && !sc.loop) { pp.hidden = still; pp.addEventListener('click', function () { if (t >= sc.dur) { t = 0; play = true; } else play = !play; touched = true; draw(); label(); go(); }); }
    steps.forEach(function (s, i) { s.addEventListener('click', function () { if (still) { t = i + 1 < sc.beats.length ? sc.beats[i + 1] - .45 : sc.dur; draw(); return; } t = sc.beats[i]; play = true; label(); go(); }); });
    new ResizeObserver(size).observe(host); if (document.fonts) document.fonts.ready.then(draw);
    new IntersectionObserver(function (e) { on = e[0].isIntersecting; go(); }, { threshold: .25 }).observe(fig);
    document.addEventListener('visibilitychange', go); label();
    fig.blocks = { add: function (n, up) { M.flames = n; if (still) { draw(); return; } if (up) M.fly = M.fly.filter(function (m) { return t - m.t < 1; }).concat({ t: t }); }, seek: function (x) { t = x; play = false; draw(); label(); } };
  });
})();
