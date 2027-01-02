/* Hide a place page's Citations list behind its summary and open it when a
   footnote reference is followed (the editor, 2027-01-02). */
(function () {
  function init() {
    var heading = document.querySelector('.place-cite-h');
    var footnotes = document.querySelector('.footnotes');
    if (!heading || !footnotes) return;
    var details = document.createElement('details');
    details.className = 'place-cites';
    details.id = 'citations';
    var summary = document.createElement('summary');
    summary.className = 'place-cite-h';
    summary.textContent = heading.textContent;
    details.appendChild(summary);
    heading.parentNode.insertBefore(details, heading);
    heading.parentNode.removeChild(heading);
    details.appendChild(footnotes);

    function openFor(hash) {
      if (!hash || hash.indexOf('#fn:') !== 0) return;
      var el = document.getElementById(hash.slice(1));
      if (el && details.contains(el)) details.open = true;
      if (el) setTimeout(function () { el.scrollIntoView({ block: 'center' }); }, 0);
    }

    document.addEventListener('click', function (e) {
      var t = e.target;
      if (!t || !t.closest) return;
      var a = t.closest('a[href^="#fn:"]');
      if (!a) return;
      var el = document.getElementById(a.getAttribute('href').slice(1));
      if (el && details.contains(el)) details.open = true;
    });
    window.addEventListener('hashchange', function () { openFor(location.hash); });
    if (location.hash) openFor(location.hash);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
