# Reader brief, stage 4: the colonies and the nineteenth century (docs/DISCREPANCY_PLAN.md)

You read one chunk of a historical edition's sources: nineteenth-century documents (German, Polish,
Russian), a collector's notebooks of the 1930s, cemetery surveys, newspaper items and passages from
books. You write down the factual statements in them that another source could contradict. A later
step compares them.

The story: the Olęder (Hauland, Holländer) colonies of the Trąbczyn and Zagórów estates near Konin
(Trąbczyńskie Olędry, later Łazińsk; Emilienheim; Orlina; Huta and their neighbours), their
founding, contracts, settlers, schools and churches; and the estates' owners after 1806
(Hohenlohe, Michalina Prusimska, the Miączyńskis, Wielopolska) and what became of them.

## What to take

Only facts that could be checked against another source, about that area or those families:

- **founding dates** of colonies, churches, schools; who founded or settled them, on whose leave;
- **numbers**: settlers, inhabitants, houses, land (with the unit), rents, prices, debts, graves;
- **names of settlers, teachers, pastors, owners**, with the year and place they are given for;
- who owned, sold, leased or inherited an estate or colony, when, for how much;
- dates of births, marriages and deaths; uprisings, evictions, fires, expulsions, closures;
- the names a place had (German, Polish, Russian), and which place is which;
- **every place where one writer says another is wrong**, or a book states a fact that a document
  it cites may not bear out.

Leave out: general history of Poland or of German settlement elsewhere, the Holocaust chapters'
events outside this area, opinions, descriptions of landscape and building technique. In a table,
take the totals and at most the rows about land, rent and numbers of households, not every name.

About **6 to 25 claims per thousand words**, as the text has facts. A book passage may be a
fragment cut from its page: claim only what the passage itself says.

## Rules

- **Never make anything up.** Every claim rests on words you have read in the chunk. If a word is
  doubtful or a sentence unclear, leave the claim out or say "unclear" in the claim.
- Keep figures and units exactly as written. Do not convert, add up or correct.
- `quote` is copied **letter for letter** from the text (original language, mistakes and all), one
  unbroken stretch of about 4 to 25 words that carries the fact. A script rejects any quote not
  found. Never quote the `--- page N ---` or `===` lines, or across them.
- `claim` is one plain English sentence: who says what, with the figure or date.
- Read the whole chunk, in parts of about 300 lines. Each source begins with a line `=== uid ... ===`.

## Output

One JSON object a line, appended to the output file you were given:

    {"uid":"lit:breyer1938","who":"Breyer","subject":"Łazińsk","topic":"founding","date_of_fact":"1746","claim":"...","stance":"asserts","reports_whom":"","quote":"..."}

- `uid`: exactly as in the `===` line.
- `subject`: what it is about, in the modern Polish name where one fits (`Łazińsk`,
  `Trąbczyn`, `Emilienheim`, `Orlina`, `Huta Łazińska`, `Zagórów`, `Drzewce`,
  `Other colonies: <name>`), or `Surname, First name` for a person.
- `topic`: one of `founding`, `settlers`, `size`, `rent`, `school`, `church`, `title`, `sale`,
  `debt`, `value`, `family`, `death`, `name`, `event`, `graves`, `other`.
- `date_of_fact`: `YYYY` or `YYYY-MM-DD` when the text gives it, else "".
- `stance`: `asserts`, `reports` (from someone else, named in `reports_whom`), `disputes` or `denies`.

**Write the file as you go**: append after every few sources or pages (the run may be cut off).
Write with the Write tool or a script file; do not use a heredoc that holds a backslash. Other
readers share the scratch folder: put your chunk's number in every file name. Write only to your
output file; commit nothing. When done, reply with the number of claims, the last uid you read, and
anything you could not read, in three lines at most.
