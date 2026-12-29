// The site works without this file; it adds four things.
(function () {
  // 1. Charts draw themselves when they come into view.
  var charts = document.querySelectorAll('.draw,.strip,.feat');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    charts.forEach(function (c) { io.observe(c); });
  } else charts.forEach(function (c) { c.classList.add('in'); });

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
    var a = e.target.closest('a.band,a.poster,a.pg'); if (!a) return;
    name(head, 'none'); name(a, 'study');
  });
  addEventListener('pageshow', function (e) { if (e.persisted) document.querySelectorAll('a.band,a.poster,a.pg').forEach(function (a) { name(a, ''); }); });
  addEventListener('pagereveal', function (e) {
    if (!e.viewTransition) return;
    var from = window.navigation && navigation.activation && navigation.activation.from, m = from && from.url && from.url.match(/research\/([^/]+)\//);
    var back = m && document.querySelector('a[data-id="' + m[1] + '"]');
    if (head) name(head, 'study'); else if (back) name(back, 'study');
    e.viewTransition.finished.finally(function () { name(back, ''); });
  });
  if (head) name(head, 'study');

  // 5. A study chart can be played again; the command can be copied.
  var still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  document.querySelectorAll('.replay').forEach(function (b) {
    var d = b.parentNode.querySelector('.draw'); if (still) return;
    b.hidden = false;
    b.addEventListener('click', function () { d.classList.remove('in'); void d.getBoundingClientRect(); requestAnimationFrame(function () { requestAnimationFrame(function () { d.classList.add('in'); }); }); });
  });
  if (navigator.clipboard) document.querySelectorAll('.copy').forEach(function (b) {
    var label = b.textContent; b.hidden = false; b.setAttribute('aria-live', 'polite');
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(b.parentNode.querySelector('code').textContent).then(function () {
        b.textContent = b.dataset.done; setTimeout(function () { b.textContent = label; }, 1800);
      }, function () {});
    });
  });

  // 6. Sponsor page: how many flames, and what they come to.
  document.querySelectorAll('.sparks').forEach(function (s) {
    var n = s.querySelector('input'), out = s.querySelector('output'), fire = s.querySelector('.sp-fire'), max = +n.max, ko = s.dataset.lang === 'ko';
    var flame = '<svg viewBox="-50 -104 100 148"><path fill="#e8501c" d="M0-100C6-62 46-46 46-8 46 22 24 40 0 40S-46 22-46-8C-46-46-6-62 0-100Z"/><path fill="#ffb347" transform="translate(0 16) scale(.5)" d="M0-100C6-62 46-46 46-8 46 22 24 40 0 40S-46 22-46-8C-46-46-6-62 0-100Z"/></svg>';
    function show() {
      var v = Math.min(max, Math.max(1, Math.floor(+n.value) || 1)), won = (v * s.dataset.won).toLocaleString('en-US');
      out.textContent = ko ? won + '원' : '₩' + won; fire.innerHTML = flame.repeat(Math.min(v, 40)); return v;
    }
    s.hidden = false;
    n.addEventListener('input', show); n.addEventListener('change', function () { n.value = show(); });
    s.querySelectorAll('button').forEach(function (b) { b.addEventListener('click', function () { n.value = show() + +b.dataset.d; n.value = show(); }); });
    show();
  });
})();
