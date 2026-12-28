/* A place page's inscriptions: the Polish text as printed and its English
   translation, one at a time by the buttons of the inscription tab bar.
   Without JavaScript both panes show, one after the other. */
(function () {
  'use strict';
  Array.prototype.forEach.call(document.querySelectorAll('.place-inscriptions'), function (sec) {
    var btns = Array.prototype.slice.call(sec.querySelectorAll('[data-inscr]'));
    if (!btns.length) return;
    function show(lang) {
      sec.setAttribute('data-inscr-lang', lang);
      btns.forEach(function (b) {
        var on = b.getAttribute('data-inscr') === lang;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    }
    btns.forEach(function (b) {
      b.addEventListener('click', function () { show(b.getAttribute('data-inscr')); });
    });
    show('pl');
  });
})();
