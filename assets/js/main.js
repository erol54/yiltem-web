// Yıltem Telekom – site betikleri
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobil menü
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a') && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Banner slider
  var slider = document.querySelector('.slider');
  if (slider) {
    var slides = slider.querySelectorAll('.slide');
    var dots = slider.querySelectorAll('.slider__dots button');
    var cur = 0, timer = null;
    function show(i) {
      cur = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) {
        s.classList.toggle('is-active', k === cur);
        s.setAttribute('aria-hidden', k === cur ? 'false' : 'true');
        s.querySelectorAll('a,button').forEach(function (el) { el.tabIndex = k === cur ? 0 : -1; });
      });
      dots.forEach(function (d, k) { d.setAttribute('aria-current', k === cur ? 'true' : 'false'); });
    }
    function start() { if (!reduce) { stop(); timer = setInterval(function () { show(cur + 1); }, 6500); } }
    function stop() { if (timer) clearInterval(timer); timer = null; }
    slider.querySelectorAll('.slider__arrow').forEach(function (b) {
      b.addEventListener('click', function () { show(cur + parseInt(b.dataset.dir, 10)); start(); });
    });
    dots.forEach(function (d, k) { d.addEventListener('click', function () { show(k); start(); }); });
    slider.addEventListener('mouseenter', stop);
    slider.addEventListener('mouseleave', start);
    slider.addEventListener('focusin', stop);
    var sx = null;
    slider.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    slider.addEventListener('touchend', function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 40) { show(cur + (dx < 0 ? 1 : -1)); start(); }
      sx = null;
    });
    show(0); start();
  }

  // Galeri filtresi
  var filters = document.querySelectorAll('.filters button');
  var items = document.querySelectorAll('.gallery figure');
  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var cat = btn.getAttribute('data-filter');
      filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      items.forEach(function (fig) { fig.hidden = !(cat === 'tumu' || fig.getAttribute('data-cat') === cat); });
    });
  });

  // Galeri büyütme
  var box = document.querySelector('.lightbox');
  if (box) {
    var boxImg = box.querySelector('img');
    var closeBtn = box.querySelector('button');
    var last = null;
    document.querySelectorAll('.gallery button, .cert__btn').forEach(function (b) {
      b.addEventListener('click', function () {
        var img = b.querySelector('img');
        boxImg.src = b.dataset.full || img.src; boxImg.alt = img.alt; last = b;
        box.classList.add('is-open'); closeBtn.focus();
      });
    });
    function close() { box.classList.remove('is-open'); if (last) last.focus(); }
    closeBtn.addEventListener('click', close);
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('is-open')) close(); });
  }

  // Dijital katalog
  var flip = document.querySelector('.flip');
  if (flip) {
    var total = parseInt(flip.dataset.pages, 10), base = flip.dataset.base, label = flip.dataset.label;
    var page = 1, img = flip.querySelector('.flip__page'), count = flip.querySelector('.flip__count');
    var prev = flip.querySelector('[data-dir="-1"]'), next = flip.querySelector('[data-dir="1"]');
    var thumbs = flip.querySelectorAll('.flip__thumbs button');
    function pad(n) { return (n < 10 ? '0' : '') + n; }
    function go(n) {
      page = Math.max(1, Math.min(total, n));
      img.classList.add('is-loading');
      var src = base + pad(page) + '.jpg';
      var pre = new Image();
      pre.onload = function () { img.src = src; img.alt = label + ' ' + page; img.classList.remove('is-loading'); };
      pre.src = src;
      count.textContent = page + ' / ' + total;
      prev.disabled = page === 1; next.disabled = page === total;
      thumbs.forEach(function (t, k) {
        var on = k + 1 === page;
        t.setAttribute('aria-current', on ? 'true' : 'false');
        if (on) {
          var strip = t.parentNode, l = t.offsetLeft - strip.offsetLeft;
          if (l < strip.scrollLeft || l + t.offsetWidth > strip.scrollLeft + strip.clientWidth) {
            strip.scrollTo({ left: l - 8, behavior: reduce ? 'auto' : 'smooth' });
          }
        }
      });
      if (page < total) { new Image().src = base + pad(page + 1) + '.jpg'; }
    }
    prev.addEventListener('click', function () { go(page - 1); });
    next.addEventListener('click', function () { go(page + 1); });
    thumbs.forEach(function (t) { t.addEventListener('click', function () { go(parseInt(t.dataset.page, 10)); }); });
    document.addEventListener('keydown', function (e) {
      if (e.target.closest('input,textarea,select')) return;
      if (e.key === 'ArrowRight') go(page + 1);
      if (e.key === 'ArrowLeft') go(page - 1);
    });
    var tx = null, stage = flip.querySelector('.flip__stage');
    stage.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx;
      if (Math.abs(dx) > 40) go(page + (dx < 0 ? 1 : -1));
      tx = null;
    });
    var full = flip.querySelector('.flip__full');
    if (full) {
      if (!flip.requestFullscreen) { full.hidden = true; }
      full.addEventListener('click', function () {
        if (document.fullscreenElement) document.exitFullscreen(); else flip.requestFullscreen();
      });
    }
    go(1);
  }

  // Teklif formu: sunucu tarafı eklenene kadar e-posta taslağı açar
  var form = document.querySelector('form[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form), body = [], first = '';
      d.forEach(function (v, k) { if (!first) first = v; body.push(k + ': ' + v); });
      window.location.href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(form.getAttribute('data-subject') + ' - ' + first) +
        '&body=' + encodeURIComponent(body.join('\n'));
    });
  }
})();
