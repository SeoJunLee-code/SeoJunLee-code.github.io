// The site works without this file; it adds five things.
(function () {
  // 1. Charts draw themselves when they come into view.
  var charts = document.querySelectorAll('.draw,.led,.feat');
  function watch() {
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    charts.forEach(function (c) { io.observe(c); });
  } else charts.forEach(function (c) { c.classList.add('in'); });
  }
  // A page made ready in advance waits until it is really opened, so nothing plays unseen.
  if (document.prerendering) document.addEventListener('prerenderingchange', watch, { once: true }); else watch();

  // 2. The Kiln still becomes the live engine on click; the thumbnails choose the scene.
  document.querySelectorAll('.stage').forEach(function (stage) {
    var screen = stage.querySelector('.screen'), play = stage.querySelector('.play'), scene = stage.querySelector('[data-scene]').dataset.scene;
    function run() {
      var old = screen.querySelector('iframe'); if (old) old.remove();
      var f = document.createElement('iframe');
      f.src = stage.dataset.demo + '?scene=' + encodeURIComponent(scene + '.kiln');
      f.title = stage.dataset.title;
      // Same origin once deployed: hide the player's developer panel so the game fills the frame.
      f.addEventListener('load', function () {
        try {
          var st = f.contentDocument.createElement('style');
          st.textContent = 'body{grid-template:100%/minmax(0,1fr)!important}aside{display:none!important}';
          f.contentDocument.head.appendChild(st); f.contentWindow.dispatchEvent(new Event('resize'));
        } catch (e) {}
      });
      screen.appendChild(f); play.hidden = true; f.focus();
    }
    play.addEventListener('click', run);
    stage.querySelectorAll('[data-scene]').forEach(function (b) {
      b.addEventListener('click', function () {
        scene = b.dataset.scene;
        stage.querySelectorAll('[data-scene]').forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        if (screen.querySelector('iframe')) run(); else screen.querySelector('img').src = b.dataset.img;
      });
    });
  });

  // 3. The featured posters overlap while scrolling: bring a covered one back when something inside it takes focus.
  document.querySelectorAll('.feats .feat').forEach(function (s, i) {
    s.addEventListener('focusin', function (e) {
      if (getComputedStyle(s).position !== 'sticky' || !e.target.matches(':focus-visible')) return;
      var top = s.parentNode.getBoundingClientRect().top + scrollY + i * s.offsetHeight;
      scrollTo({ top: top, behavior: 'auto' });
    });
  });

  // 4. Page to page, a study header grows out of the panel that led to it, and shrinks back on return.
  var name = function (el, n) { if (el) el.style.viewTransitionName = n; }, head = document.querySelector('.study');
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a.row-s,a.poster,a.pg'); if (!a) return;
    name(head, 'none'); name(a, 'study');
  });
  addEventListener('pageshow', function (e) { if (e.persisted) document.querySelectorAll('a.row-s,a.poster,a.pg').forEach(function (a) { name(a, ''); }); });
  addEventListener('pagereveal', function (e) {
    if (!e.viewTransition) return;
    var from = window.navigation && navigation.activation && navigation.activation.from, m = from && from.url && from.url.match(/research\/([^/]+)\//);
    var back = m && document.querySelector('a[data-id="' + m[1] + '"]');
    if (head) name(head, 'study'); else if (back) name(back, 'study');
    e.viewTransition.finished.finally(function () { name(back, ''); });
  });
  if (head) name(head, 'study');

  // 5. Research index: the verdict legend filters the posters. The choice is kept in the address (?verdict=refuted).
  var legend = document.querySelector('.legend'); if (!legend) return;
  var showing = document.querySelector('.showing'), status = showing.querySelector('[role=status]');
  function filter(v) {
    var n = 0;
    legend.classList.toggle('on', !!v);
    legend.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.verdict === v ? 'true' : 'false'); });
    document.querySelectorAll('.theme').forEach(function (t) {
      var left = 0;
      t.querySelectorAll('.poster').forEach(function (p) { p.hidden = !!v && !p.classList.contains('p-' + v); if (!p.hidden) left++; });
      t.hidden = !left; n += left;
    });
    showing.hidden = !v; status.textContent = v ? n + (document.documentElement.lang === 'ko' ? '' : ' ') + status.dataset.unit : '';
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-verdict]'); if (!b) return;
    var v = b.getAttribute('aria-pressed') === 'true' ? '' : b.dataset.verdict, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
    history.replaceState(null, '', location.pathname + (v ? '?verdict=' + v : ''));
    if (document.startViewTransition && !still) document.startViewTransition(function () { filter(v); }); else filter(v);
    if (!b.dataset.verdict) legend.querySelector('button').focus({ preventScroll: true });   // its own button has just been hidden
  });
  var first = new URLSearchParams(location.search).get('verdict');
  if (first && legend.querySelector('[data-verdict="' + CSS.escape(first) + '"]')) filter(first);
})();
