// Yifan Jiang — homepage interactions (no dependencies)
(function () {
  // Scholar stats: refreshed daily by the GitHub Action into /data/scholar.json
  var stats = document.querySelector('[data-scholar]');
  if (stats) {
    fetch(stats.getAttribute('data-scholar') + '?t=' + Date.now())
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!d) return;
        [['citations', 'c'], ['h_index', 'h'], ['i10_index', 'i']].forEach(function (p) {
          var el = stats.querySelector('[data-k="' + p[1] + '"]');
          if (el && d[p[0]] != null) el.textContent = Number(d[p[0]]).toLocaleString('en-US');
        });
        var u = stats.querySelector('[data-k="u"]');
        if (u && d.updated) u.textContent = d.updated;
      })
      .catch(function () {});
  }

  // News: show more / less
  var nb = document.querySelector('[data-news-toggle]');
  if (nb) {
    nb.addEventListener('click', function () {
      var list = document.querySelector('.news');
      var open = list.classList.toggle('open');
      nb.textContent = open ? 'Show less' : nb.getAttribute('data-more');
    });
  }

  // Publication filters + search
  var chips = document.querySelectorAll('.chip[data-f]');
  var search = document.querySelector('.search');
  if (chips.length) {
    var cur = 'all';
    var apply = function () {
      var q = (search && search.value || '').toLowerCase().trim();
      document.querySelectorAll('.paper').forEach(function (p) {
        var f = p.getAttribute('data-f').split(' ');
        var okF = cur === 'all' || f.indexOf(cur) >= 0;
        var okQ = !q || p.textContent.toLowerCase().indexOf(q) >= 0;
        p.classList.toggle('hidden', !(okF && okQ));
      });
      document.querySelectorAll('.yr').forEach(function (h) {
        var n = h.nextElementSibling, any = false;
        while (n && !n.classList.contains('yr')) {
          if (n.classList.contains('paper') && !n.classList.contains('hidden')) any = true;
          n = n.nextElementSibling;
        }
        h.style.display = any ? '' : 'none';
      });
    };
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.remove('on'); });
        c.classList.add('on');
        cur = c.getAttribute('data-f');
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
    var h = (location.hash || '').replace('#', '');
    if (h) { var c0 = document.querySelector('.chip[data-f="' + h + '"]'); if (c0) c0.click(); }
  }
})();
