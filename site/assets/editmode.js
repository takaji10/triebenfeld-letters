/* Edit mode (docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 5; the editor,
   2026-12-05: "every text in paragraphs on person and place pages is
   editable").

   The footer's "Edit mode" button turns the mode on and off; the choice is kept
   in the browser (localStorage 'tf-edit-mode') until it is switched off.
   While it is on:
   - a document page opens the layout editor as with `?edit` (letter.js asks
     window.tfEditMode());
   - a person or place page loads page-text-editor.js, which makes the page's
     paragraphs editable and exports the changes for
     pipeline/review/import_page_texts.py. */
(function () {
  'use strict';
  var KEY = 'tf-edit-mode';
  var SELF = (document.currentScript && document.currentScript.src) || '';

  function on() {
    try { return localStorage.getItem(KEY) === '1'; } catch (e) { return false; }
  }
  window.tfEditMode = on;

  var btn = document.getElementById('editmode-toggle');
  function show() {
    if (!btn) return;
    var isOn = on();
    btn.setAttribute('aria-pressed', isOn ? 'true' : 'false');
    btn.classList.toggle('is-on', isOn);
  }
  show();
  if (btn) {
    btn.addEventListener('click', function () {
      try { localStorage.setItem(KEY, on() ? '0' : '1'); } catch (e) { return; }
      show();
      location.reload();
    });
  }

  if (on() && SELF && document.querySelector('.person-page')) {
    var s = document.createElement('script');
    s.src = SELF.replace(/editmode\.js(\?.*)?$/, 'page-text-editor.js');
    document.body.appendChild(s);
  }
})();
