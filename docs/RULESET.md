# The content ruleset

What every addition or correction to the site must pass, without reading the
whole of `WORKING_NOTES.md` first. The owning documents still hold the full
rules: `EDITORIAL_RULES.md` for the text, `HOUSE_STYLE.md` for prose,
`CITATION_STYLE.md` for references, `NEW_UNIT.md` for the procedure,
`DATA_MODEL.md` for the data, and `WORKING_NOTES.md` for the traps and the
editor's working rules. If this sheet and one of them differ, the owning
document wins and this sheet gets fixed.

## Before a commit

Rebuild what the change touches, then run:

```
python pipeline/check_rules.py          # everything below, about two minutes
python pipeline/check_rules.py --fast   # the new checks + the fast gates (seconds)
```

The last lines print the seven manual checks (`M1` to `M7`) that need a
person's eye. Read the relevant ones, not all seven every time. The deploy
workflow runs `verify_site.py` and then `check_rules.py --ci`, which runs every
read-only content gate: the pipeline self-check, the literature/news/newspaper/
place indexes, the mention joins, the canonical-name and place-descriptor
checks and the gazetteer check. `--fast` runs only the newest checks plus the
pipeline, mention-join, canonical-name, place-descriptor and gazetteer gates.

## Automated checks

| | Rule | Checked by |
|---|---|---|
| **A01** | Every authored YAML file parses and has no duplicate mapping keys. | `check_rules.py` |
| **A02** | Every holding has complete `unit.yml` metadata, known languages, types, eras and prepared keys, no `TODO`, and both `about` pages once it holds text. | `check_rules.py` |
| **A03** | The built site contains no `TODO`/`FIXME`/`PLACEHOLDER`, unrendered Liquid, Windows drive path or `file://` address. | `check_rules.py` |
| **A04** | No holding's facts are written into pipeline code, and no record is keyed by the archive's document number alone. | `check_pipeline.py` |
| **A05** | Built pages match the corpus character-exact; every document and translated page is present; internal links resolve; nothing is fetched from outside; hidden works and photographs stay off the pages; references, bibliography, to-do page, quotations and set-apart voices agree with their sources. | `verify_site.py` |
| **A06** | People, place, literature and newspaper mentions join to real slugs; each index has every new hit ruled; the gazetteer's footnotes and links resolve; each holding's description agrees with the documents it cites; every qualifying glossary word is an entry or ruled out; published English carries no unruled manuscript variant of a settled name (`uncanonical_names.py`, accepted hits with reasons in `reference/uncanonical_allowed.yml`); place descriptors either match the register or are accepted with a reason in `reference/place_descriptor_allowed.yml` (`check_place_descriptors.py --check`). | the index, gazetteer, mentions, canonical-name, place-descriptor, holdings-text and glossary gates called by `check_rules.py` |
| **A07** | A translated document keeps the English of every page; a page the publisher would hold back fails the run rather than disappearing. | `publish_translations.py` and `verify_site.py` |
| **A08** | Published English (translations, summaries and reader-facing prose) carries no unconditional forbidden render from `reference/translation_glossary.yml`; conditional rules stay with `check_translations.py`. | `check_rules.py` (R04) |

## Manual checks

- **M1 — Evidence and the text.** Every reading, name, date and figure comes
  from the source opened in the turn that writes it. Work one document at a
  time; after a usage limit, resume or context break, reopen every image or
  source before writing from it, and record anything not opened as "not read".
  Never fill in from context; uncertainty stays marked; no correction is made
  from sense alone. Images are read by two independent readers and settled by
  the main session; a sub-agent writes only where its brief says, never
  commits, and its "not read" list is checked before its file is used. The
  documents come before books or the web; a disagreement is flagged in
  `NEEDS_CONFIRMATION.md` and the source's `notes.md`. `EDITORIAL_RULES.md`
  says what may be corrected without asking. Estimated dates from a
  genealogical database never enter the edition's prose; only a citable
  source's stated date enters, keeping its "ca".
- **M2 — Propagation.** A corrected reading, name, date or figure is carried
  through the translation, the summary, the indexes, the timeline, the
  connections, the captions and any prose that rests on it. Read that prose
  again against the new text. After a name ruling, run
  `pipeline/review/uncanonical_names.py` and settle every hit. A rebuild that
  passes is not a propagation check.
- **M3 — Prose and citations.** Read new reader-facing text against
  `HOUSE_STYLE.md`: no method talk, no cryptic statements, a first mention
  takes "a", every paragraph names its subject, no colons stringing clauses
  together, the standard tile and references forms. Check what a place is in
  `places.yml` before calling it a town, village, colony or settlement;
  `pipeline/review/check_place_descriptors.py --check` must pass, and a
  descriptor that is right for the period or the source goes with its reason
  in `reference/place_descriptor_allowed.yml`.
  Names come from `reference/people.yml` and `places.yml`. Fix English through
  `reference/english_forms.yml` or `reference/english_corrections.yml`, never
  hand-edit `site/_data/translations/` alone. Run the `humanizer` skill before
  prose ships. Citations follow `CITATION_STYLE.md` and are built from the
  records, not typed on the page.
- **M4 — What the new source owes the site.** Check the list in
  `NEW_UNIT.md`, section 8: about pages in both languages, people, places,
  glossary, timeline, era essay, connections, bibliography, mentions and
  index rulings, and the cross-corpus question. Before translating a
  manuscript holding, run `pipeline/review/voice_audit.py --unit <slug>` and
  settle voices and catchwords; rule the people the build cannot see
  (`names_without_entry.py`, `zero_mention_rulings.json`) and take bio years
  from documents, not letter numbers. When adding a name, place or glossary
  match pattern, count what it hits and read a sample line before keeping it.
  For a literature work, item, place source, photograph, cemetery or map,
  follow its owning plan and remember rights, visibility, captions,
  orientation and straightening.
- **M5 — The editor and money.** Ask the editor only what the rules cannot
  settle, and ask it on a short spot sheet, not as a long list or a chat
  dump; Claude starts the sheet's server and gives only the address to open,
  never a command for the editor to run. The editor reads no German: put an
  English rendering or the scan in front of them, and let the checks carry
  accuracy drawn from the German. No paid model run without the editor's
  agreement to that run. Never change their folds, answers, transcriptions or
  other files. Publish only at their word; after a push confirm the "Build
  and deploy" run succeeded, and say when work or lessons are unpushed. Never
  delete or overwrite anything outside this repository and the two tile
  repositories (the session's own scratchpad excepted).
- **M6 — The record.** Rulings go in their owning place: a word the English
  must not use in `reference/translation_glossary.yml`; a spelling in
  `people.yml` or `places.yml`; a prose ruling in `HOUSE_STYLE.md`; a text
  ruling in `EDITORIAL_RULES.md` or the holding's `rulings.yml` and
  `notes.md`. Keep `NEEDS_CONFIRMATION.md`, `reference/todo.yml` and the
  changelog true; apply an answer export only through
  `pipeline/todo/import_answers.py` (check, then `--write`), add a new task
  as an item and close a finished item in the same sitting, then run
  `pipeline/todo/build_todo.py`. Write what was learned into
  `WORKING_NOTES.md` or the owning document in the same sitting, commit it,
  and end every report on committed work with a `Lessons:` line.
- **M7 — Build hygiene.** Edit the authored source; never hand-edit
  `dataset/`, `site/_data` or other generated files. Rebuild what the change
  touches. `pipeline/regenerate.py` accepts only `--unit <slug>` and `--site`:
  any other argument, `--help` included, is ignored and starts a full rebuild.
  Inspect `git status units/` afterwards and restore other holdings' working
  files it rewrote. Never start a second rebuild while one is running; two
  sessions in one checkout use a worktree. Write scripts with the Write tool,
  not a heredoc carrying backslashes. In an OpenCode session the two Claude
  Code hooks do not run: run this check yourself and say the hooks were not
  running. Never weaken or remove a gate or hook without the editor's word.
  Use LF line endings.

## Where to look when a check fails

| What failed | Read |
|---|---|
| a reading, a mark, a correction | `docs/EDITORIAL_RULES.md` |
| a sentence, heading, caption or page | `docs/HOUSE_STYLE.md` |
| a reference | `docs/CITATION_STYLE.md` |
| adding a holding or a new source | `docs/NEW_UNIT.md`, `docs/CONNECTIONS.md`, and the source's plan |
| a mention, person, place or glossary item | `docs/DATA_MODEL.md`, `docs/GLOSSARY_PLAN.md` |
| a tool, a shell or a hook trap | `docs/WORKING_NOTES.md`, the heading named in `CLAUDE.md` |
