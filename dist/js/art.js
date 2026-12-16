/* Моушен журнала: прогресс чтения, заголовок по словам, проявление при прокрутке. */
(function () {
  var d = document, root = d.documentElement;
  if (!root.classList.contains('mo')) return;
  var page = d.querySelector('.art, .jr');
  if (!page) return;
  var isArt = page.classList.contains('art');

  if (isArt) {
    var bar = d.createElement('div'); bar.className = 'readbar'; d.body.appendChild(bar);
    var hero = page.querySelector('.ahero img'), tick = false;
    var prog = function () {
      tick = false;
      var r = page.getBoundingClientRect(), h = r.height - innerHeight;
      bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, Math.max(0, -r.top / h)) : 1) + ')';
      if (hero) { var hr = hero.parentNode.getBoundingClientRect(); if (hr.bottom > 0 && hr.top < innerHeight) hero.style.transform = 'translateY(' + (-hr.top * 0.06).toFixed(1) + 'px) scale(1.06)'; }
    };
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(prog); } }, { passive: true });
    prog();
  }

  var h1 = page.querySelector('h1');
  if (h1) {
    var i = 0;
    (function split(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(d.createTextNode(w)); return; }
            var o = d.createElement('span'); o.className = 'w';
            var s = d.createElement('span'); s.textContent = w; s.style.transitionDelay = (i++ * 60) + 'ms';
            o.appendChild(s); frag.appendChild(o);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) split(n);
      });
    })(h1);
    setTimeout(function () { h1.classList.add('in'); }, 60);
  }

  var sel = isArt
    ? '.ahead .meta,.ahead .lead,.ahero,.short,.short dl div,.art>h2,.art>h3,.art>p,.art>ul,.art>ol,.art>figure,.tbl,.art>blockquote,.srcs,.jrel h2,.jcard'
    : '.mast,.mast .row,.cover figure,.cover>div,.jcard';
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting || e.boundingClientRect.bottom < 0) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.08 });
  Array.prototype.forEach.call(d.querySelectorAll(sel), function (el) {
    el.classList.add('rv-a');
    if (el.matches('.short dl div,.jcard')) {
      var k = Array.prototype.indexOf.call(el.parentNode.children, el) % 3;
      if (el.matches('.short dl div')) k = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.style.transitionDelay = Math.min(k, 8) * 90 + 'ms';
    }
    io.observe(el);
  });
  /* при прыжке по якорю или быстрой прокрутке проявляем всё, что осталось выше экрана */
  var late = false;
  addEventListener('scroll', function () {
    if (late) return; late = true;
    setTimeout(function () {
      late = false;
      Array.prototype.forEach.call(d.querySelectorAll('.rv-a:not(.in)'), function (el) {
        if (el.getBoundingClientRect().bottom < 0) { el.classList.add('in'); io.unobserve(el); }
      });
    }, 150);
  }, { passive: true });
})();
