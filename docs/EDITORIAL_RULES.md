# Editorial rules

What gets changed in a transcription, what does not, and who decides.

These are the bars a proposed correction has to clear. They exist so that
adjudication is the same in January and in June, on the letters and on the
deeds, and so that the editor is asked only about what the rules genuinely
cannot settle. Every one of them was arrived at by making the decision once and
writing down the reason.

The governing principle, from which the rest follows:

> **Transcribe what the page says, not what it ought to say.** A visibly
> doubtful reading is a better outcome than a confident wrong one. Where
> evidence cannot settle a reading, it is left alone rather than guessed at.

---

## What may be corrected without asking

A proposal is applied when the transcribed form is demonstrably not a word, and
the proposed reading is pinned by something other than plausibility:

| the evidence | example |
|---|---|
| the corpus knows the word and not the transcription — a hapax against a form attested three times or more | `berahlen` → `bezahlen` (173 occurrences) |
| the same instrument spells it correctly elsewhere | `Hypotheken Kuche` → `Buche`, as page 9 has it |
| a fixed chancery or legal formula | `maßen könntet` → `folgendermaßen lautet` |
| a word broken across a line and mended on the wrong half | `ver-/abgerüdeter` → `ver-/abredeter` |
| the parallel clause in a twin document | `in eine Bonification` → `nie eine`, as the duplicate reads |
| a numbered run that must be sequential | `§XIII, §IV, §XV` → the middle is `§XIV` |

Two constraints on all of these. The change must be **one slip**, not a
reading: a proposal further than about 0.6 similarity from what stands on the
page is a guess at a corrupt word, however right it may be in sense
(`Früffrichter` → `Erbpächter` is refused, and is probably correct). And it must
be **word for word**: a proposal that adds or drops words is restructuring the
sentence, which is an editorial act.

## What is never changed without the editor

- **Place names that are simply garbled.** The editor's ruling: a mangled
  place-form is usually transcription damage, not a different place -
  `Traperiner` is Trąbcziner, `Wun` is Wien, `Owringen` is Öhringen, `Königubern`
  is Königsberg. Where the proposed form is a place the canon already knows,
  correct it. The one exception is the exception that matters: a change that
  moves a reading between **Trąbczyn, Wrąbczyn and Wrąbczynek** alters which
  village is meant, and only the editor makes it. Note what is NOT evidence for
  such a change: the three are neighbours, so a letter written at Trąbczyn may
  perfectly well discuss Wrąbczyn, and two of them named in one letter is
  ordinary rather than suspicious.

- **Names.** Of people and of places. `Wittowes`, `Breschlau`, `Marianton`,
  `Rzadkowski` stay as written. A name silently improved destroys the evidence
  that the reading was wrong, and place-name variants are frequently the whole
  question: **Wrąbczyn, Wrąbczynek and Trąbczyn are three different villages.**
  The exception the editor has granted: where the *same instrument* spells the
  name another way, the internal witness settles it — Greust signs *Gneust*,
  Chmura signs *Chmara*, Glenth is *Glenck* on page 1.
- **Figures.** Never re-derived, only read. A sum that reads 23000 in the German
  reads 23000 in the English, even where the arithmetic of the surrounding
  schedule says otherwise. A figure reached by calculation — "five per half-year
  implies ten annually" — is a finding, not a correction.
- **Abbreviations.** `Mund: 22 gg.` in a fee table, `JJWW`, `Rzplity`, `c. a.`
  are the scribe's own. They are never expanded silently: the page's letters
  stay, and an expansion is added only in square brackets where it is
  certain (the ruling of 2026-11-22 below, "Abbreviations are expanded in
  square brackets").
- **Diacritics and orthography in Polish and Latin.** `Rzadkowski` without its
  nasal may be exactly what the page carries; `sub paena executiones` is
  chancery Latin as written.
- **Grammar.** Case endings, agreement, tense. `eine Vergleich` for `einen`
  changes nothing a reader needs and asserts a letterform nobody saw.
- **Anything that reverses meaning on an inference.** `verboten` → `gebothen` in
  the clause about Polish protocols would rewrite what the parties asked for.
  Such a discrepancy is usually worth more than the fix.
- **Watch-list confusions.** `Anweisung`/`Abweisung`, `committirt`/`exmittirt`.
  The whole checking apparatus exists to *not* decide these mechanically.

## Where the line falls on marks

Marks of doubt are evidence and are never quietly removed. Applying a fix that
would delete a `[?]`, `[word?]` or `[...]` needs the editor. The marker total is
checked before and after every pass for exactly this reason.

A section mark misread as `5` is corrected to `§`, because `5` is not a section
mark and occurs once. A section mark rendered `S.` is left, because it recurs
across documents and reads as a transcription convention rather than a slip.

## Who proposes, who decides

Proposals come from the translator: rendering a document is the most thorough
reading it ever gets, and it reports what it could not make sense of. Those
reports are mined by `pipeline/review/transcription_fixes.py`, which anchors
each to a page id and a corpus line, and by
`pipeline/review/unmarked_doubts.py`, which finds the places where the English
admits doubt and the German does not.

The model then rules on everything the bars above can settle and records **why**
each remaining row needs a person — a name, a figure, a reading rather than a
slip. The editor sees that shorter sheet, not the raw one. On 14526 that was 478
proposals reduced to about 90 real questions.

Rulings live in `units/<slug>/transcription_decisions.csv`, which is **tracked
and authored** — not in `review/`, which is generated and git-ignored. A ruling
survives every rebuild of the sheet, and is keyed on what the row says rather
than where it sits.

## Rulings the editor has given, standing until withdrawn

- A document is one **package**: an instrument together with the enclosures
  filed with it. Do not sub-divide into one record per enclosure.
- **Paragraph breaks** are visible on the page: a line noticeably shorter than
  the page's own median ends a paragraph.
  In 14525 the line must also hold three words or fewer unless it closes its
  sentence, a page's last line counts too unless it is a catchword, and a run
  of short lines breaks on its own only where both hold two words or fewer
  (`paragraphs:` in its `unit.yml`).
- **Figures grouped by thousands** (editor, 2026-10-03) in the reading text
  and the English: 316000 is shown 316,000, with the comma the documents
  themselves use where they group ("36,000 rtt"). The transcription keeps the
  page's figures. Four-digit numbers are grouped only before a currency or
  measure or where they cannot be a year; years and archive numbers
  (Nr. 12765) are not. `pipeline/numerals.py`, applied by corpus_pages.py and
  english_forms.py.
- **Catchwords** (editor, 2026-10-03): the word a scribe wrote at the foot of
  a page to announce the next stays in the transcription, because it is on the
  page, and is said once in the reading text and the English. The line-break
  pass drops those that stand on a line of their own; the rest (one at the end
  of a full line, one the transcription misread, a section number repeated
  overleaf) are listed in `units/<slug>/catchwords.yml`, and the English is
  kept in step by `reference/english_corrections.yml`. A word repeated across
  a page break that the sentence needs ("mit Kolno. || Kolno grentzet") is
  not a catchword and stays.
- **Section numbering runs in sequence.** A number that breaks the run is a
  machine misreading of the numeral, not a scribe's lapse.
- Some German documents carry a few lines of **Polish**, and they are source
  text: translate them, do not treat them as corrupt German.
- **A word that cannot be read is not completed with a guess** (editor,
  2026-10-05: "better leave it as uncertain"). The text gives only the
  letters that are read, as `[Rev…?]`, or `[?]`. A thought about what the
  word might be goes into the holding's `intake/unresolved.md`, and never
  into a summary.
- **An unread word in the English** (the editor, 2026-11-22, on the margin
  note of Nr. 421, whose English came out as "Es [sind?] [wir?] Acta
  [t?]orm[?] has the two in this Storstell[s?] rohl[?] ..."): the English
  never carries the original's letters. Where the passage fixes the sense,
  the English gives the sense with `[?]` after it ("the petition[?]");
  where it does not, `[...]`. A line that is mostly unread is `[...]` with
  the few words that are read. Names are the exception: a name stays in the
  form the transcription reads, with its marks of doubt. This withdraws the
  in-session translators' rule "words still unread are kept as written".
- **More than one voice on a sheet is set apart, never run on** (the editor,
  2026-11-22: "In documents where there's more than one voice (like a reply
  to a letter on the same page as the letter), we need to find a way to make
  this clear"). The edition already had the way, and now has four kinds, each
  listed in its own file in the holding's folder and shown in a labelled box
  in every view: `office_notes.yml` (written by the receiving office: received
  marks, the official's notes, the decision taken on the paper),
  `margin_notes.yml` (a note in the margin), `sideways.yml` (written
  sideways), and since 2026-11-22 `hand_notes.yml` (a second voice in another
  hand on the same sheet: a reply or decision written beneath, such as the
  King's own-hand refusal under Goldbeck's promemoria, Nr. 3067). Each block in
  the English begins with its label line ("[Written by the receiving
  office:]", "[Written in the margin:]", "[Written in another hand:]"), one per
  voice (two notes by two hands are two blocks: Massow's note and the decision
  in the margin of Nr. 421, doc. 1); where the document's own text follows on
  the same page, "[The document continues:]" ends the block (not shown on the
  site). A voice that is merely a signature or a date under the writer's own
  text is not a second voice. Italic is not used for voices: it is free for
  what the documents underline.
  **How a voice is shown, and the writers** (the editor, 2026-12-19, on the mock-up of 2026-12-17):
  the main text stays plain. Another voice is an indented block under a thin rule in a muted
  colour (no shading), with a title in small type ending in a colon; a routine mark (a file
  number, a date, a postage or fee note) is one quiet grey line with no title. The kinds differ in
  the rule's style as well as its colour (solid, dashed, double, dotted). Titles: "Margin note:",
  "Receiving office:", "Issuing office:"; for a second hand, **the writer's name where the page gives
  it** ("Goldbeck's reply:", "Stägemann's reply:", "Friedrich Wilhelm II:"; a title never begins with "the": a ruler is
  given by name, not as "the King") **otherwise "Writer 2:"**, and the same writer
  keeps the same number throughout a document: whoever writes the main text is writer 1 (never
  shown), the next hand met is 2, a third is 3, and a hand that returns on a later page has its
  number again. Each block in a voice file says which: `writer: N`, optionally `title:` and
  `title_de:`; `routine: true|false` overrides the default (an office block of 24 words or fewer is
  routine, an issuing office's block always is). Judging that two blocks are one writer is done on
  the images (same slant, letter forms and ink at the same scale); say so in the unit's notes.
- **Abbreviations are expanded in square brackets** (the editor, 2026-11-22:
  "Expand S.W. and S.N. in the transcription as well, using square
  brackets. In general, when finding abbreviations, they should be expanded
  like this"). The letters on the page stay, and the supplied ones follow
  in brackets with no mark of doubt, in the transcription and the reading
  text alike: `S[karbnikowi] W[schowskiemu]`, `S[tarosta] N[ieszczewicki]`,
  as `B[erlin]` and `G[oldbeck]` already were. Only where the expansion is
  certain: from the document itself, a witness (another copy, the person's
  titles in other documents), or the one possible sense; the grounds go in
  the holding's notes. Where it is not certain, the abbreviation stands as
  written and the possibility goes in `intake/unresolved.md`. The English
  gives the expanded sense ("Treasurer of Wschowa"). Applied first to Nr.
  421; it holds for every holding worked on from now, and for the older ones
  when they are next worked on. **The chancery's routine forms too** (the
  editor, 2026-11-22: "The chancery's routine forms should be expanded"):
  `d[en].`, `v[on]`, `c[urrentis].`, `M[anu] p[ro]p[ria]`, `pr[aesentatum].`,
  `S[eine]r.`, each as the grammar and the document's own written-out forms
  require. A sign that is not letters (`#`, `./.`) stays as it is; the
  English gives the word. Ordinals ("8.ten", "16t") are not abbreviations.
  **An abbreviation of several words is expanded with a space between the
  words**, though the page writes the letters together (the editor,
  2026-11-22: "W[ielmożnemu]J[egomości]Panu - remember that this is three
  words, so there should be a space"): `W[ielmożnemu] J[egomości] Panu`,
  `pro C[ent].`.
  **The Latin tilde forms** (the editor, 2026-11-27): the tilde is dropped and
  the supplied letters follow in brackets, as the case requires
  (`Calissien[sibus]`, `Cond[escensio]nis`); **a doubled consonant that marks
  the plural is written once**: `Citt~` is `Cit[ationes]`. **A form whose
  expansion is not certain keeps its tilde** ("Leave them with a tilde"), and
  no doubtful expansion such as `notificat[am?]` is written.
  **A contraction with letters missing in more than one place brackets each
  gap** (the editor, 2026-11-27: "Each gap should be bracketed"):
  `vn~tis` is `v[e]n[ien]tis`, `Mttis~` is `M[ajes]t[a]tis`, `Cong~bus` is
  `Con[ju]g[i]bus`, `Illmum et Rdmum` is `Ill[ustrissi]mum et R[everen]d[issi]mum` (the editor, 2026-11-27: "Illustrissimum et Reverendissimum"). Where the clerk's letters could be placed in the word in
  more than one way, the placing with fewer brackets is taken
  (`Condsnis~` is `Cond[escen]s[io]nis`).
  **The court books' "ott~" is `ol[im]`** (the editor, 2026-11-29 and 2026-12-01): an o with the doubled
  looped letter before the name of a dead person is olim, "the late".
  **No modern name beside a word** (the editor, 2026-11-27: "I don't want to see
  expansions handled like this: 'Pos~[Poznan]' and 'Calis[ssens?][Kalisz]' - I
  don't want the modern spelling beside the word. I just want the word
  expanded"). A place adjective is expanded in the Latin, the ending as the
  sentence requires: `Pos~[Poznan]` is `Pos[naniensi]` (in Palatinatu et
  Districtu), `Calis[ssens?][Kalisz]` is `Calis[siensi]`, `Covalien[sis?][Kowal]`
  is `Covalien[sis]` (Tribuni). Where the letters are not a stem to expand
  (`Pyzdra[Pyzdry?]`), the clerk's letters stand alone. The modern name belongs
  in the English and the index, never in the transcription. Applied to Poznań
  Gr.1181 the same day (seven words).
  **The court books' routine forms written out stay as they are** (the editor,
  2026-11-27, on the Latin audit's spot sheet): where the transcriptions write
  the clerk's routine abbreviations out without brackets ("Pro Parte" for
  "Pro Pte", "Ministerialis Regni Generalis" for "M. R. G.", "Domini",
  "Bonorum"), they are left so; the audit brackets only the tilde forms.
  **Nothing on the page is ever dropped** (the editor, 2026-11-27: "Write the
  titles out in every royal citation if they were there to begin with ... You
  should not be considering dropping anything in the transcribed text,
  ever!"). Where the page writes the king's titles out, the transcription
  gives every one of them; "etc." stands only where the page writes it. No
  shortening, "…" or "etc." of the transcriber's own is left in a text.
- **An initial that is read, with the name supplied**, is written with the
  supplied letters in square brackets and no mark of doubt (`G[oldbeck]`,
  `A[lvensleben]`), and only where the name follows from something other
  than the unread letters, such as the office the signer held. The reason
  is given in the holding's notes.
- **Modern spelling beside the scribe's spelling** (editor, 2026-10-06). The
  Polish of the Prusimski-era court books was transcribed in modern
  spelling in many places, to make it easier to read. That is accepted,
  and each document says which it is: `as written`, `partly modern` or
  `modern` (`rulings.yml`, shown on the document's page and said on the
  holding's page). A text is not converted in either direction, and a
  modernised form is not corrected "back" on one page. Latin is given as
  written, with abbreviations filled out.
- **Each entry of a court book is a document** (editor, 2026-10-06). A
  court book is not a file about one matter: its entries are years apart
  and unrelated to their neighbours, so the package rule above does not
  apply to it. A run of one-line register notes of one sitting is one
  document; a long entry with older decrees copied into it is one
  document.
- **Pages of a court book are whole pages** (editor, 2026-10-06): an
  opening is cut at the fold and the page kept entire, never cropped to
  the entry. The editor approves the folds and which halves are kept.
- **Struck-out text is not transcribed** (editor, 2026-10-05). Where a writer
  struck words out, the edition gives the text as he corrected it and leaves
  the deleted words out. A deletion that matters to the sense is described in
  the holding's notes; it is not printed.
- **A translation of the time written beside a document is not transcribed**
  where the original is given (editor, 2026-10-05, on the German columns
  beside the Polish letters of III. HA MdA, III. Nr. 12367: "the Polish is
  enough"). It may still be used as a witness for the original.
- `Tromczin` is **Trąbczyn**.
- **Kurrent minims: `nw` reads as `mr` or `mw`.** `n` is two minims and `w`
  adds two more, so the run in `Anweisung` resolves as readily to `Amreisung`
  or `Amweisung` - neither of which is a German word. Where a reading of that
  shape appears, the test is whether any German word fits it at all; twice now
  the answer has settled the page. Same class as the r/n ambiguity that gives
  `Trieberfeld` for `Triebenfeld`.
- **`Anweisung` has two senses and only one of them is the rare pair.** The
  financial sense - an order to pay, as in `eine sichere Anweisung` on 100,000
  Rthl - is what `Abweisung` could be confused with. `Anweisung des Försters`
  is direction or instruction, cannot take `Abweisung` in the genitive, and is
  not ambiguous. The rare-pair gate flags every occurrence of either sense by
  design: it is catching the translator's silence, not an error, and the
  editor rules.
- Standardise `Głażewo` (it was `Głazewo` until 2026-09-15); standardise the
  Trąbczyn spellings; leave Wrąbczyn and Wrąbczynek alone.
- **Places ruled on 2026-09-15, for every holding.** The edition prints
  **Zagórów**, not Zagorowo, and **Kamionna**, not the register's Kamionno.
  Kaemen is Kamionna's German name, as the documents themselves say. **Betsche**
  stays the edition's name for Pszczew, and the era's introduction says they are
  one place. The villages of the Betsche estate are Świechocin, Stoki, Łowyń,
  Głażewo, Dormowo, Stołuń, Kuligowo, Szarcz, Zielomyśl and Silna. Popowo is the
  village bordering Kolno.
- **Oe 1 Bü 14525 standardises names in the transcription itself**, on the
  editor's instruction, departing for that holding from the rule below that names
  are standardised only in the English. The Polish form of a place takes the
  edition's spelling (`Swiegaszin` is written Świechocin). German names
  (Betsche, Kaemen, Kulm) and adjectives built on a place name (Zagorower,
  Lowiner) stay as the page has them. The page spelling of every change is kept,
  line by line, in `units/oe1bu14525/transcription_decisions.csv`.
- **Everything goes into English** in the translation. A German word may stand
  only where English has no equivalent, and the termbase marks each of those
  `policy: keep`. A title, rank or office is translated even when it stands
  next to a name: `Fürst zu Hohenlohe-Ingelfingen` is the Prince of
  Hohenlohe-Ingelfingen.
- **Names are standardised in the English, never in the transcription.** These
  are two different questions and the distinction has to stay sharp:
    * the **transcription** is diplomatic. `pages[].diplomatic` reproduces the
      page, and `build_site_data.verify()` and `pipeline/verify_site.py` both assert a
      character-exact round trip, so an accident here fails the build loudly;
    * the **English**, the display name and the entity index all use the
      canonical form, from `reference/people.yml` and `reference/places.yml`.
      The translator is given those spellings as a table and uses them where a
      page's spelling is listed - and copies the page exactly where it is not.
      It is not asked to decide which is which.
  The German spelling survives in three places canonicalisation cannot touch:
  the transcription itself, `names[].de` in the translation, and `mentions[]`
  in `dataset/index/people.json`. So standardising the English costs no
  evidence.
- The place canon is applied to `r['place']`, which is *derived* from the
  dateline. It is never applied to `pages[].diplomatic`.
- A spelling the edition has **not** settled is matched but not canonicalised:
  the entity carries `canonical: false` and no rendering is issued for it. The
  Actuarius of the Stillfried court is Kaleschke in the 1805 Power of Attorney
  and Koleschke elsewhere, and the register calls that unresolved - so both
  find the person and neither is imposed on the English.
- Where this edition and `Consistency_Register.md` disagree about a name, the
  **register wins**. It is the book's settled standard, and the point of the
  entity index is to stay interoperable with it rather than compete with it.
- **Dates of birth and death are not taken from a genealogical database**
  (the editor, 2026-10-22). The Minakowska pages, and works of their kind,
  carry estimated dates by the thousand - their "?1710-" tokens, their
  "prawdopodobnie" and "około" forms - and an estimate repeated in the
  edition's prose reads as evidence. So: an estimated date is **never taken
  into the edition's prose**, not into a person entry, a bio, a summary or
  the family of a person's page, whatever person it concerns, and however
  many works print it. Inside the work's own text it stands, as printed.
  A date enters the edition's prose only where a source the edition can
  cite states it. Where that source writes "ca", the date keeps its "ca",
  and NEEDS_CONFIRMATION keeps it open to qualification from the documents.
- **Always tag a Zelmer/Celmer/Zellmer** (editor, 2026-10-31). The family the
  book follows is tagged wherever the name appears, in whatever spelling or
  script the page has - `Celmer`, `Cellmer`, `Zelmer`, `Zellmer`, the Russian
  tables' `Цельмеръ` - and its inflected forms, in every holding.
  `reference/people.yml` carries the one entry all of this is built on
  (`zelmer`, whose `match` already grades the road); a new unit needs no
  further ruling for the name, and a wanted mention of a Zelmer that a build
  does not fetch is a defect in the entry, not in the document.
- **A burnt text is completed in square brackets where no fact is added**
  (the editor, 2026-11-13, AGAD 1/432/0/1/139). Words that the twin text, the
  printed or written form, or the grammar fix are written in the
  transcription in square brackets with no question mark, "Superin[tendenten]",
  "[Hochwürden dem]", the G[oldbeck] convention; the English does the same.
  A lost figure, name, place or date stays `[...]` (in the English "[text
  lost]"). A negation was supplied there ("[nich]t vorhanden") only at the
  editor's word, the "t" being on the page and the twin report agreeing: ask
  before supplying another. The rule was given for that holding; ask before
  applying it to another.
