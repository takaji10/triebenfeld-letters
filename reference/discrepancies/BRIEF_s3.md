# Reader brief, stage 3: claim lists from the court books (docs/DISCREPANCY_PLAN.md)

You read one chunk of a historical edition's documents: entries from Polish court books of
1589-1788, in Latin and old Polish, with a church visitation, a tax register and a few pieces of
family literature. You write down the factual statements in them that another document could
contradict. A later step compares them.

The story: the estate of Trąbczyn near Konin and Zagórów and the families that held it, above all
the Trąmpczyński (Otto-Trąmpczyński) and then the Prusimski, their marriages into other families
(Chełmski, Zielonacki, Radoliński and others), their debts, sales and lawsuits, the neighbours at
Łukom (Łukomia) and the abbey of Ląd.

## What to take

Only facts that could be checked against another document:

- **deaths** (who, when, where, who the heirs were); births, **marriages**, widowhood, remarriage;
- **kinship**: who is whose son, daughter, widow, brother, sister, heir, guardian, with the words
  that say so. These matter most, with the two below;
- **title**: who held Trąbczyn, a village, a share or a mortgage, how they came by it (sale,
  inheritance, dowry, pledge, lease, exchange), and when; what an act recites of **earlier deeds**,
  with their year and sum;
- **sums**: prices, dowries, debts, pledges, legacies, penalties paid, with the coin;
- dates and places of events: contracts, sales, judgments, visits of the court, violence, fires;
- what somebody did or did not do, received or paid, especially where the other side says otherwise;
- **every place where one party or witness says another is wrong, forged, concealed or forgot**.

Leave out: the legal formulae, the penalties a party only asks for, each side's arguments of
right, summons routine, courtesies, the names of court officers and messengers, field-by-field
boundary description (keep the date, the parties and anything it says about who owned what).

About **4 to 10 claims a short entry** where it has that many facts. A long decree split into
pages: about **4 to 8 claims for every page that carries facts**; do not stop at a total. Every
recital of an older deed or inventory is at least one claim.

## Rules

- **Never make anything up.** Every claim rests on words you have read in the chunk. If a word is
  doubtful or a sentence unclear, leave the claim out or say "unclear" in the claim. Do not fill in
  a first name, a relationship or a year the text does not give.
- Keep figures and coins exactly as written. Do not convert, add up or correct.
- `quote` is copied **letter for letter** from the text (old spelling, mistakes and all), one
  unbroken stretch of about 5 to 25 words from one page that carries the fact. A script rejects any
  quote not found. Never quote the `--- page N ---` or `===` lines.
- `claim` is one plain English sentence: who says what, with the figure or date. Use names, not "he".
  Where two people share a name, say which: "Antoni Prusimski, starost, son of ...", as far as the
  text says.
- Read the whole chunk, in parts of about 300 lines. Each document begins with a line
  `=== uid | dated | from | to | place ===`. A long document may continue from, or into, another chunk.

## Output

One JSON object a line, appended to the output file you were given:

    {"uid":"app536046-1","who":"the court","subject":"Trąbczyn","topic":"title","date_of_fact":"1744","claim":"...","stance":"asserts","reports_whom":"","quote":"..."}

- `uid`: exactly as in the `===` line.
- `who`: the party or writer making the statement (the court, a named plaintiff, a witness).
- `subject`: what it is about. For a person use `Surname, First name` (`Prusimski, Antoni`,
  `Prusimska, Katarzyna`, `Chełmski, Stanisław`; Polish nominative, not the Latin case form). For
  land use the modern name: `Trąbczyn`, `Łukom`, `Zagórów`, `Other estates: <name>`. For a debt
  `Debt to <creditor>`.
- `topic`: one of `death`, `family`, `title`, `sale`, `dowry`, `debt`, `payment`, `value`,
  `lawsuit`, `violence`, `boundary`, `office`, `travel`, `conduct`, `knowledge`, `other`.
- `date_of_fact`: `YYYY` or `YYYY-MM-DD` when the text gives it, else "".
- `stance`: `asserts`, `reports` (from someone else, named in `reports_whom`), `disputes` (says
  another is wrong; name them in `reports_whom`) or `denies`.

**Write the file as you go**: after every 4 or 5 documents or pages append their claims (the run may
be cut off). Write with the Write tool or a script file; do not use a heredoc that holds a
backslash. Write only to your output file; commit nothing. When done, reply with the number of
claims, the last uid and page you read, and anything you could not read, in three lines at most.
