/* The Bibliography page's contents column (the editor, 2026-12-21): on a wide screen it stands beside the entries and
   follows the reader down the page; on a phone it is a bar at the top that opens and closes. It marks the section and
   the archive or dictionary the reader is in, and opens only that section's sub-list. */
(function () {
  'use strict';
  var nav = document.querySelector('.bib-nav');
  if (!nav) return;
  var det = nav.querySelector('details');
  var wide = window.matchMedia('(min-width: 64rem)');
  function layout() { det.open = wide.matches; }
  layout();
  if (wide.addEventListener) wide.addEventListener('change', layout); else wide.addListener(layout);
  nav.classList.add('bib-js');

  var links = Array.prototype.slice.call(nav.querySelectorAll('a[data-spy]'));
  var targets = links.map(function (a) { return document.getElementById(a.getAttribute('data-spy')); });
  var ticking = false;

  function spy() {
    ticking = false;
    var cur = 0;
    for (var i = 0; i < targets.length; i++) {
      if (targets[i] && targets[i].getBoundingClientRect().top <= 130) cur = i;
    }
    links.forEach(function (a, i) {
      var on = i === cur;
      a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
    });
    var topLis = nav.querySelectorAll('.bib-nav-list > li');
    var curLi = links[cur].closest('.bib-nav-list > li');
    Array.prototype.forEach.call(topLis, function (li) { li.classList.toggle('cur', li === curLi); });
    var onLink = links[cur];
    if (wide.matches && onLink.getBoundingClientRect) {
      var box = nav.getBoundingClientRect(), r = onLink.getBoundingClientRect();
      if (r.top < box.top + 8 || r.bottom > box.bottom - 8) onLink.scrollIntoView({block: 'nearest'});
    }
  }
  function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(spy); } }
  window.addEventListener('scroll', onScroll, {passive: true});
  window.addEventListener('resize', onScroll);
  nav.addEventListener('click', function (e) {
    if (!wide.matches && e.target.closest && e.target.closest('a')) det.open = false;
  });
  spy();
})();
