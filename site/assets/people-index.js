/* The People page's three views (_includes/people.html). The page is the era
   view; this script adds the switch. A-Z and By mentions take every person's
   primary card out of its era section into one flat list (the cards are moved,
   not copied, so their document lists keep working) and hide the second cards
   of people who belong to two eras; By era puts them back. */
(function () {
  'use strict';
  var list = document.getElementById('people-list');
  var bar = document.querySelector('.people-views');
  if (!list || !bar) return;
  var dirBar = bar.querySelector('.people-dir');
  var cards = Array.prototype.slice.call(list.querySelectorAll('.person[data-primary]'));
  var slots = cards.map(function (c) {
    var s = document.createElement('span');
    s.hidden = true; s.className = 'people-slot';
    c.parentNode.insertBefore(s, c);
    return s;
  });
  var flat = document.createElement('div');
  flat.className = 'people-flat'; flat.hidden = true;
  list.appendChild(flat);
  var collator = (window.Intl && Intl.Collator) ? new Intl.Collator('de', { sensitivity: 'base' }) : null;
  function byName(a, b) {
    var x = a.getAttribute('data-name'), y = b.getAttribute('data-name');
    return collator ? collator.compare(x, y) : (x < y ? -1 : x > y ? 1 : 0);
  }
  var view = 'era', dir = 'az';

  function toEra() {
    cards.forEach(function (c, i) { slots[i].parentNode.insertBefore(c, slots[i]); });
    flat.hidden = true;
    Array.prototype.forEach.call(list.querySelectorAll('.people-era'), function (s) { s.hidden = false; });
  }
  function toFlat() {
    var sorted = cards.slice().sort(function (a, b) {
      if (view === 'mentions') {
        var r = (+b.getAttribute('data-count')) - (+a.getAttribute('data-count'));
        return r === 0 ? byName(a, b) : r;
      }
      var n = byName(a, b);
      return dir === 'za' ? -n : n;
    });
    var frag = document.createDocumentFragment();
    sorted.forEach(function (c) { frag.appendChild(c); });
    flat.appendChild(frag);
    flat.hidden = false;
    Array.prototype.forEach.call(list.querySelectorAll('.people-era'), function (s) { s.hidden = true; });
  }
  function render() {
    list.setAttribute('data-view', view);
    if (view === 'era') toEra(); else toFlat();
    dirBar.hidden = view !== 'az';
    Array.prototype.forEach.call(bar.querySelectorAll('[data-view]'), function (b) {
      var on = b.getAttribute('data-view') === view;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on);
    });
    Array.prototype.forEach.call(dirBar.querySelectorAll('[data-dir]'), function (b) {
      var on = b.getAttribute('data-dir') === dir;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on);
    });
  }
  bar.hidden = false;
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (!b) return;
    if (b.hasAttribute('data-view')) view = b.getAttribute('data-view');
    else if (b.hasAttribute('data-dir')) dir = b.getAttribute('data-dir');
    else return;
    render();
  });

  // The search bar: every card (a person in two eras has two) is shown or
  // hidden by its name and description; an era with no card left is hidden,
  // and an era's "Other people" opens while a search finds someone in it.
  var sbox = document.querySelector('.people-search');
  var q = document.getElementById('people-q');
  if (sbox && q) {
    sbox.hidden = false;
    var allCards = Array.prototype.slice.call(list.querySelectorAll('.person'));
    var fold = function (s) {
      return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '')
        .replace(/ł/g, 'l').replace(/Ł/g, 'L').toLowerCase();
    };
    var hay = allCards.map(function (c) {
      var bio = c.querySelector('.bio');
      return fold(c.getAttribute('data-name') + ' ' + (bio ? bio.textContent : ''));
    });
    var nOut = sbox.querySelector('.people-search-n');
    var wasOpen = new Map();

    // Every name in the documents: the first search fetches the names that
    // have no card, and the spellings the documents use for those that do.
    var more = document.querySelector('.people-more');
    var others = null, asked = false, docs = {};
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
    function ask() {
      if (asked || !more) return;
      asked = true;
      Promise.all([more.getAttribute('data-names'), more.getAttribute('data-cards')].map(function (u) {
        return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
      })).then(function (d) {
        d[1].forEach(function (c) { docs[c.uid] = c; });
        others = d[0].others.map(function (o) { return { n: o[0], alt: o[1], uids: o[2], hay: fold(o[0] + ' ' + o[1].join(' ')) }; });
        allCards.forEach(function (c, i) {
          var f = d[0].forms[c.getAttribute('data-slug')];
          if (f) hay[i] += ' ' + fold(f.join(' '));
        });
        search();
      }).catch(function () { asked = false; });
    }
    function showMore(words) {
      if (!more) return;
      more.hidden = !words.length;
      if (!words.length) return;
      var base = more.getAttribute('data-base');
      var hits = (others || []).filter(function (o) { return words.every(function (w) { return o.hay.indexOf(w) !== -1; }); });
      more.querySelector('.people-more-h').hidden = !hits.length;
      more.querySelector('.people-more-list').innerHTML = hits.slice(0, 40).map(function (o) {
        var links = o.uids.filter(function (u) { return docs[u]; }).map(function (u) {
          var c = docs[u];
          return '<a href="' + esc(base + c.url) + '">' +
            esc((window.UNITS && window.UNITS[c.unit]) || c.unit) + ', ' + esc(c.id) + '</a>';
        });
        return '<li><b>' + esc(o.n) + '</b>' + (o.alt.length ? ' <span>(' + esc(o.alt.join(', ')) + ')</span>' : '') + ' ' + links.join('; ') + '</li>';
      }).join('');
      var a = more.querySelector('.people-more-all a');
      a.textContent = a.getAttribute('data-text').replace('%s', q.value.trim());
      a.href = more.getAttribute('data-search') + '?q=' + encodeURIComponent(q.value.trim());
    }

    q.addEventListener('focus', ask);
    q.addEventListener('input', function () { ask(); search(); });
    function search() {
      var words = fold(q.value).split(/\s+/).filter(Boolean);
      var shown = {};
      allCards.forEach(function (c, i) {
        var hit = words.every(function (w) { return hay[i].indexOf(w) !== -1; });
        c.classList.toggle('people-miss', !hit);
        if (hit) shown[c.getAttribute('data-slug')] = 1;
      });
      Array.prototype.forEach.call(list.querySelectorAll('.people-others'), function (d) {
        if (!wasOpen.has(d)) wasOpen.set(d, d.open);
        d.open = words.length ? !!d.querySelector('.person:not(.people-miss)') : wasOpen.get(d);
        if (!words.length) wasOpen.delete(d);
      });
      Array.prototype.forEach.call(list.querySelectorAll('.people-era'), function (s) {
        s.classList.toggle('people-miss', words.length > 0 && !s.querySelector('.person:not(.people-miss)'));
      });
      var n = Object.keys(shown).length;
      nOut.textContent = words.length ? n + ' / ' + cards.length : '';
      showMore(words);
    }
  }

  // Arriving at /people/#slug: show the card (its era's "others" may be
  // folded) and its document list opens (doc-list.js).
  function fromHash() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    var el = id && document.getElementById(id);
    if (!el || !list.contains(el)) return;
    for (var n = el.parentNode; n && n !== list; n = n.parentNode) {
      if (n.tagName === 'DETAILS') n.open = true;
    }
    el.scrollIntoView();
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();
