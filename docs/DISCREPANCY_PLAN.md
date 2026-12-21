# Finding where the sources disagree: plan

Asked for by the editor on 2026-12-13, after Michalina's account of her father's death (I. HA Rep. 74,
Nr. 4680) was set against the other documents: "find more discrepancies like this and note them ... important
observations that helps set the story straight." **Finished 2026-12-21: the pilot, stages 2 to 6 and
a closing check are done (to-do t970 closed). A new holding gets its own stage in `stages.yml`.**

## What is in scope

About 690 documents in 64 holdings (roughly 420,000 words in the original languages, 490,000 in English), the
holding descriptions, summaries, person and place pages, era essays, timeline and literature.

A finding is a fact the story turns on, given differently in two places:

1. **One document against another** (a petition against the official's answer to it).
2. **One person against themselves**, at different times or to different recipients.
3. **A document against the literature.**
4. **A document against what the site says** in its own prose. This is a mistake to correct, not a finding
   to publish.

Not findings: spellings, a clerk's slip with no bearing, rounded figures. Lawsuits disagree by nature, so for
the court books only differences about facts are taken (dates, deaths, marriages, sums, who held what and
when), not the two sides' opposing claims of right.

## Method

Reading documents in pairs would be too costly and would miss things. Each document is read once for what it
claims, and the claims are then compared.

1. **Claim list.** Sonnet readers take one holding at a time and write, for each document, every checkable
   statement: who says it, about whom or what, the date or figure given, whether it is asserted, reported
   from someone else or disputed, and the exact words. A script checks that the quoted words are in the text
   of that document.
2. **Grouping.** A script sorts the claims by person, estate and kind of fact, using the names the index
   already knows, so that all statements about one death, sale, debt or journey stand together.
3. **Comparison.** A reader goes through each group and marks the conflicts, and also every place where one
   writer says another is wrong ("sie vergisst", "plus d'art que de verite"): these are the richest.
4. **Check.** Claude opens both documents, and the page images where a figure, date or name decides it, and
   settles what the difference is: our own transcription or translation error, a slip, different knowledge at
   the time, or an account that serves the writer. The last is always marked as an inference.
5. **Already noticed?** Before a finding is called new, the officials' answers, the literature, the holding's
   description and `NEEDS_CONFIRMATION.md` are read for it. (Kircheisen had made the point about Michalina in
   1817.)

## Where findings go

- **One register**, `reference/discrepancies.yml`: the question, each version with its document, what speaks
  for each, and the status (open, settled, not worth noting). Nothing is recorded only in a chat.
- **For readers**, once approved: a short section in the description of the holding concerned, as in
  Nr. 4680, and a link between the documents on their own pages.
- **Questions only the editor can settle** become to-do items.

## Order

1. **Pilot: Prusimski, Michalina and the confiscated estates** (the Berlin files and the two Warsaw ones,
   about 70 documents). Interested parties, officials who answer them, and a biography to set beside them.
2. **Hohenlohe and Triebenfeld:** the letters against the ministry files.
3. **The Prusimski court books:** family, deaths, sums and title to Trąbczyn.
4. **The Olęder colonies and the nineteenth century:** contracts, tables, Breyer's notebooks, the literature.
5. **The medieval documents and what remains.**
6. **The site's own prose** against the claim list: person pages, place pages, era essays, timeline.

After the pilot the editor sees the findings and what they cost in usage, and decides whether and how to go
on. A rough guess for the whole corpus is several million sub-agent tokens, spread over many sittings; the
pilot will replace the guess with a figure. No paid model runs: the sub-agents run on the editor's
subscription. Each holding's claim list is committed when done, so that a usage limit loses nothing.

## For the editor to decide

1. Where readers see findings: in each holding's description with links between documents (proposed), or also
   on one page listing all of them.
2. Whether the pilot starts with the Prusimski group (proposed).
3. How findings are reviewed: in one list at the end of each step (proposed), or one by one.

## The pilot (2026-12-13)

71 documents of ten holdings, Pachoński's entry and the site's prose about the family. Three Sonnet readers
wrote 563 claims (`reference/discrepancies/claims/`), every quote found in its source by
`pipeline/review/claims_group.py`; Claude compared the grouped list and checked each candidate in the
documents. The register is `reference/discrepancies.yml`: one finding already on the site, five put to the
editor (t971 to t975), three noted as minor, and one error of the site's own, corrected.

**Cost:** about 585,000 sub-agent tokens for the reading (some 8,000 a document), and one reading of the
grouped list by the main session (about 40,000). For the whole corpus that suggests 5 to 9 million
sub-agent tokens: the pilot holds a fourteenth of the original text and a tenth of the documents.

**What worked:** documents in which one writer answers another; a petitioner's earlier and later petitions
set side by side; a signature as a fact. **For the next stage:** give readers the official's name where the
document's head lacks it, and keep claims about third parties (the list of condemned in Nr. 3067 gave some
forty claims of no use) to the persons the group is about.

**Decisions taken by default** (the editor did not answer them): findings go to the holding's description
once approved; they are reviewed in one batch after each stage.

## Stage 2 (2026-12-14)

Oe 1 Bü 9454, 14525 and 14526, seven ministry and contract holdings, Triebenfeld's memoir in Dorow and
Łukasiewicz: 23 Sonnet readers wrote 1,726 claims (`claims/s2-*.jsonl`), about 4 million sub-agent tokens;
the comparison and the checks took the main session about 300,000. Six findings put to the editor (t976 to
t981), four noted, the pilot's finding on Michalina's mother's estates corrected (t974).

**What went wrong:** five readers gave thin lists (42 to 53 claims where others gave 62 to 94); a second pass
by the same agent added about 30 to 45 claims each. The pilot had reported half of a two-sentence statement.
**For the next stage:** compare each list's count before closing it; before a finding is written up, read
the whole of each document it rests on, never the claim line alone; where the finding is about what a writer
meant to say, look at the page: struck-out drafting is not transcribed, and it decided one finding here.

## Stage 3 (2026-12-14)

The Prusimski court books, the visitation of 1790-91, the tax table and the family literature: ten
Sonnet readers wrote 795 claims (`claims/s3-*.jsonl`), about 1.3 million sub-agent tokens. The yield
was small: lawsuits disagree by nature, and most differences were the two sides' claims. One finding put
to the editor (t983, the biographical dictionary on who held Trąbczyn), one reading to rule on (t984),
one reading error of the edition's own corrected (the visitation of Zagórów: 35 masses in 1783), and
two noted.

**What went wrong:** a self-check (`pipeline/check_pipeline.py`) had been failing on the stage list
written into `claims_export.py`; the list is now `stages.yml`. Several candidates were readers'
misunderstandings (a late "Antoni, brother of Paweł" is the uncle; a partition's year is not a
guardianship's). **For the next stage:** open the text for every candidate before it is called one.

## Stage 4 (2026-12-14)

The nineteenth-century documents, Breyer's notebooks, the cemetery surveys, the press items and the
passages of the books that name the area: 12 Sonnet readers wrote 1,066 claims (`claims/s4-*.jsonl`),
about 1.5 million sub-agent tokens, and one more compared them (about 370,000), giving 21 candidates.
Two put to the editor (t985, t986), two flagged in NEEDS_CONFIRMATION, the rest noted in the register
or already known.

**What worked:** a sub-agent made the comparison, and the main session only checked candidates.
`claims_export.py` can now take only the paragraphs of a book that name the area (`near` in
`stages.yml`).

## Stage 5 (2026-12-14): what was left, without the medieval documents

The passages of Held (1801), the Neue Feuerbraende (1807), Guradze, the Materialien (1861), Pachonski
and Kucharski that name the story's people and estates, the Ossolineum letter and the 1761 page of the
Lad copy-book: 98 claims (`claims/s5-*.jsonl`), about 140,000 sub-agent tokens. One addition to an open
question (t979, a fourth price for Triebenfeld's estates). The medieval documents are left out at the
editor's word; Frost, Maczak and Paciorkowski as general works.

## Stage 6 (2026-12-15): the site's own prose

About 70,000 words (era essays, 66 holding descriptions, person pages, gazetteer entries, timeline;
the medieval ones left out) in ten chunks (`pipeline/review/prose_export.py`), each checked by one
Sonnet reader against the documents (`review/discrepancies/s6_NN.md`, about 2.8 million sub-agent
tokens): about 85 candidates. Claude opened the documents behind the chief ones and corrected the
English directly: the six era essays, 40 holding descriptions, the person pages (`genealogy.yml`,
`people_bios.yml`), the timeline and one summary, about 100 edits. **Not changed:** the German (the
editor, 2026-12-15: "Don't bother updating the German right now", t987), the gazetteer entries (the
editor's own text, t988), the rendering of komornik (t989), the date of letter 101 (t990), and a few
low-confidence points. Among the errors: the Radolinski claim told the wrong way round, a court
placed at Poznan, four wrong links, Szetlewek told as sold when the sale fell through, the exchange
told out of order, the commission of 1775 said to have ended the dispute (the Tribunal did, in 1782).

## Closing check (2026-12-21)

A comparison of `stages.yml` and the claim lists with the holdings, books, press items and places found one
source of the main story that no stage had read, the Miączyński page of Minakowska's database, and the prose
written on 21 December (the answers to t973 to t990), which came after stage 6. Two Sonnet readers, about
330,000 sub-agent tokens. The page gave 25 claims (`claims/s7-01.jsonl`) and four small differences of date
from Żychliński, noted in the register. The prose, about 5,000 words, gave 14 findings; Claude opened the
documents behind them. Nine were corrected: the "more art than truth" quotation cited to the wrong document
in two holdings; Trąbczyn left out of the Prince's claim (Nr. 12765); three statements in Nr. 1413 (whom the
confiscation decree was aimed at, the claim called her only one, the dictionary's 1798); 1778 credited to a
necrology the edition has not seen; whose edict it was (Nr. 3705); a link on the era page; Martin Hunt, who
was handed back in November 1782 and not in March; the year of Emilienheim's renaming in the name list. Five
in the editor's own
gazetteer text were put to them and corrected at their word the same day (t1009).

Not read, as before: the medieval documents (the editor's word) and the general works (Frost, Mączak,
Paciorkowski, Janocki). Waiting on the editor: t971, t972.
