// Yıltem Telekom – site betikleri
(function () {
  // Mobil menü
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Galeri filtresi
  var filters = document.querySelectorAll('.filters button');
  var items = document.querySelectorAll('.gallery figure');
  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var cat = btn.getAttribute('data-filter');
      filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      items.forEach(function (fig) {
        fig.hidden = !(cat === 'tumu' || fig.getAttribute('data-cat') === cat);
      });
    });
  });

  // Galeri büyütme
  var box = document.querySelector('.lightbox');
  if (box) {
    var boxImg = box.querySelector('img');
    var closeBtn = box.querySelector('button');
    var last = null;
    document.querySelectorAll('.gallery button').forEach(function (b) {
      b.addEventListener('click', function () {
        var img = b.querySelector('img');
        boxImg.src = img.src;
        boxImg.alt = img.alt;
        last = b;
        box.classList.add('is-open');
        closeBtn.focus();
      });
    });
    function close() { box.classList.remove('is-open'); if (last) last.focus(); }
    closeBtn.addEventListener('click', close);
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('is-open')) close(); });
  }

  // Teklif formu: sunucu tarafı eklenene kadar e-posta taslağı açar
  var form = document.querySelector('form[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var body = [];
      d.forEach(function (v, k) { body.push(k + ': ' + v); });
      var subject = 'Web sitesi teklif talebi - ' + (d.get('Ad Soyad') || '');
      window.location.href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body.join('\n'));
    });
  }
})();
