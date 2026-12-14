# Reader brief, stage 6: the site's own prose (docs/DISCREPANCY_PLAN.md)

You check one chunk of what a historical edition's website says in its own words (era essays,
holding descriptions, person biographies, place entries, timeline events) against the edition's
documents. The story: the estate of Trąbczyn and Zagórów near Konin, the Trąmpczyński and
Prusimski families, the Prussian confiscation of 1796 and the grant to Prince
Hohenlohe-Ingelfingen, the agent Triebenfeld, the return to Michalina Prusimska in 1807, the
Olęder colonies.

## What to find

A factual statement in the prose that a document says otherwise, or that the source it cites does
not bear out: a wrong date, sum, name, relationship, office, place, order of events, who did or
owned what; two pages of the site that say different things; an inference written as a fact.
Not findings: style, spelling, rounded figures, omissions that mislead nobody, things the prose
marks as doubtful.

## How to check

For every checkable statement (dates, sums, kinship, ownership, "first", "never", "because"):
look for it in the claim lists (`reference/discrepancies/claims/*.jsonl`, one statement a line,
use Grep) and in the documents (`dataset/documents/<uid>.json`: `text` is the original,
`text_english` the translation). Books are in `literature/<work>/`. Documents outrank books. Where
the prose names its source, open that source.

**Before you report anything, open the document and read the whole passage, the sentence before
and after it included.** A claim line alone proves nothing. Do not report what
`reference/discrepancies.yml` or `docs/NEEDS_CONFIRMATION.md` already records. Never make
anything up; if you could not check a thing, do not report it as wrong.

## Output

Write your findings with the Write tool to `review/discrepancies/s6_NN.md` (NN your chunk
number), most serious first; for each:

- **File**: the path from the `===` line
- **The site says**: the exact sentence, copied
- **The document says**: uid and a short verbatim quote
- **Suggested correction**: one sentence, plain English
- **How sure**: and why

If the chunk has no finding, write the file saying so and name roughly how many statements you
checked. Change no other file, commit nothing. Other readers share the scratch folder: put your
chunk's number in any file name. Reply in three lines at most: findings, statements checked,
anything not checked.
