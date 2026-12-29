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
    var a = e.target.closest('a.band,a.poster'); if (!a) return;
    name(head, 'none'); name(a, 'study');
  });
  addEventListener('pageshow', function (e) { if (e.persisted) document.querySelectorAll('a.band,a.poster').forEach(function (a) { name(a, ''); }); });
  addEventListener('pagereveal', function (e) {
    if (!e.viewTransition) return;
    var from = window.navigation && navigation.activation && navigation.activation.from, m = from && from.url && from.url.match(/research\/([^/]+)\//);
    var back = m && document.querySelector('a[data-id="' + m[1] + '"]');
    if (head) name(head, 'study'); else if (back) name(back, 'study');
    e.viewTransition.finished.finally(function () { name(back, ''); });
  });
  if (head) name(head, 'study');

  // 5. Commands and account numbers can be copied; the chosen amount is repeated on the account card.
  function copier(b, get) {
    var label = b.textContent; b.hidden = false; b.setAttribute('aria-live', 'polite');
    b.addEventListener('click', function () {
      function say(s) { b.textContent = s; setTimeout(function () { b.textContent = label; }, 2200); }
      if (!navigator.clipboard) return say(b.dataset.fail || label);
      navigator.clipboard.writeText(get()).then(function () { say(b.dataset.done); }, function () { say(b.dataset.fail || label); });
    });
  }
  document.querySelectorAll('.copy').forEach(function (b) { copier(b, function () { return b.parentNode.querySelector('code').textContent; }); });
  document.querySelectorAll('.cp').forEach(function (b) { copier(b, function () { return b.dataset.num; }); });
  document.querySelectorAll('.opts input').forEach(function (i) { i.addEventListener('change', function () { var a = document.querySelector('.pay [data-amt]'); if (a) a.textContent = i.value; }); });

  // 6. Kiln: every flame added flies into the fire.
  document.querySelectorAll('.sparks').forEach(function (s) {
    var n = 1, o = s.querySelector('output'), ko = s.dataset.lang === 'ko', card = document.querySelector('.acc.k [data-amt]');
    s.querySelector('.sp-row').hidden = false;
    s.querySelectorAll('button').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = +b.dataset.d; n = Math.max(1, Math.min(1000, n + d));
        var w = (n * s.dataset.won).toLocaleString('en-US'); w = ko ? w + '원' : '₩' + w;
        o.textContent = s.dataset.out.replace('{n}', n).replace('{w}', w); if (card) card.textContent = w;
        var f = document.querySelector('.kn .mo'); if (f.blocks) f.blocks.add(n, d > 0);
      });
    });
  });
})();
