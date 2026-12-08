/* The text editor of person and place pages, loaded by editmode.js while
   Edit mode is on (docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 5).

   Every paragraph of the page's text becomes editable. The source links set
   inside a paragraph (the citations after a fact) cannot be edited. A
   changed paragraph is kept in local storage under
   'tf-text:<path>', with its original text, so nothing is lost when the
   page is left. "Export" downloads one file, page_texts_<date>.json, with the
   changes of every page; pipeline/review/import_page_texts.py writes them
   into the reference files for Claude to check and rebuild. Nothing on the
   site changes until then. */
(function () {
  'use strict';
  var root = document.querySelector('.person-page');
  if (!root) return;
  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2);
  var DE = LANG === 'de';
  var PATH = location.pathname;
  var KEY = 'tf-text:' + PATH;
  var FIXED = '.life-src, .gen-src, .ipa, a.ref-link, .refs-doc a';

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || null; } catch (e) { return null; }
  }
  function save(rec) {
    try {
      if (rec && Object.keys(rec.edits).length) localStorage.setItem(KEY, JSON.stringify(rec));
      else localStorage.removeItem(KEY);
    } catch (e) { /* private mode */ }
  }
  // The paragraph's own words, without the source links set inside it.
  function own(p) {
    var c = p.cloneNode(true);
    c.querySelectorAll(FIXED).forEach(function (n) { n.remove(); });
    return c.textContent.replace(/\s+/g, ' ').trim();
  }

  var paras = Array.prototype.filter.call(root.querySelectorAll('p'), function (p) {
    return !p.closest('nav, .viewbar, .editmode-bar') && own(p).length > 0;
  });
  var h1 = root.querySelector('h1');
  var rec = load() || { path: PATH, lang: LANG, title: h1 ? h1.textContent.trim() : document.title, edits: {} };

  paras.forEach(function (p, i) {
    var id = p.getAttribute('data-origin') || ('p' + i);
    var original = own(p);
    p.setAttribute('contenteditable', 'true');
    p.setAttribute('spellcheck', 'true');
    p.classList.add('editable-text');
    p.querySelectorAll(FIXED).forEach(function (n) { n.setAttribute('contenteditable', 'false'); });
    var e = rec.edits[id];
    if (e && e.old === original) {
      // put the saved words back, keeping the fixed links at the end
      var fixed = Array.prototype.slice.call(p.querySelectorAll(FIXED));
      p.textContent = e.new + (fixed.length ? ' ' : '');
      fixed.forEach(function (n) { p.appendChild(n); });
      p.classList.add('text-changed');
    } else if (e) {
      e.stale = true;          // the page's text has changed since: kept, flagged
    }
    p.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter') ev.preventDefault();   // one paragraph stays one
    });
    p.addEventListener('paste', function (ev) {
      ev.preventDefault();
      var t = (ev.clipboardData || window.clipboardData).getData('text').replace(/\s+/g, ' ');
      document.execCommand('insertText', false, t);
    });
    p.addEventListener('input', function () {
      var now = own(p);
      if (now === original) { delete rec.edits[id]; p.classList.remove('text-changed'); }
      else {
        rec.edits[id] = { old: original, new: now, src: p.getAttribute('data-origin') || '' };
        p.classList.add('text-changed');
      }
      save(rec);
      count();
    });
  });

  // ---- the bar ----------------------------------------------------------------
  var bar = document.createElement('div');
  bar.className = 'editmode-bar';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', DE ? 'Bearbeitungsmodus' : 'Edit mode');
  var note = document.createElement('span');
  var exp = document.createElement('button');
  exp.type = 'button';
  exp.textContent = DE ? 'Exportieren' : 'Export';
  var undo = document.createElement('button');
  undo.type = 'button';
  undo.textContent = DE ? 'Änderungen dieser Seite verwerfen' : 'Discard this page’s changes';
  bar.appendChild(note); bar.appendChild(exp); bar.appendChild(undo);
  root.insertBefore(bar, root.firstChild);

  function allKeys() {
    var out = [];
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (k && k.indexOf('tf-text:') === 0) out.push(k);
      }
    } catch (e) { /* private mode */ }
    return out;
  }
  function count() {
    var here = Object.keys(rec.edits).length, pages = allKeys().length;
    note.textContent = DE
      ? 'Bearbeitungsmodus: Absätze sind bearbeitbar. Geändert auf dieser Seite: ' + here + '; Seiten mit Änderungen: ' + pages + '.'
      : 'Edit mode: the paragraphs can be edited. Changed on this page: ' + here + '; pages with changes: ' + pages + '.';
  }
  count();

  exp.addEventListener('click', function () {
    var pages = allKeys().map(function (k) {
      try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; }
    }).filter(Boolean);
    var d = new Date(), pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var day = d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
    var blob = new Blob([JSON.stringify({ kind: 'page_texts', exported: d.toISOString(), pages: pages }, null, 1)],
                        { type: 'application/json' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'page_texts_' + day + '.json';
    document.body.appendChild(a); a.click(); a.remove();
  });
  undo.addEventListener('click', function () {
    if (!confirm(DE ? 'Alle Änderungen dieser Seite verwerfen?' : 'Discard all changes on this page?')) return;
    try { localStorage.removeItem(KEY); } catch (e) { /* private mode */ }
    location.reload();
  });
})();
