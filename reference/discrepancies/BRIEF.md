# Reader brief: claim lists (docs/DISCREPANCY_PLAN.md)

You read one chunk of a historical edition's documents (mostly German, about 1794-1832) and write down
the factual statements in them that another document could contradict. A later step compares them.
The story: Prince Friedrich Ludwig zu Hohenlohe-Ingelfingen, his estates (among them Trąbczyn, Zagórów
and Kamień in Prussian Poland, given to him by the King from confiscations, and Schlawentzitz and other
estates in Silesia), his debts and creditors, and his agent, the war councillor von Triebenfeld.

## What to take

Only facts **the story turns on**, checkable against another document:

- sums of money: prices, debts, loans, revenues, values, sizes of estates (with the unit);
- dates and places of events: deaths, births, marriages, journeys, sales, grants, judgments, contracts signed;
- who owned, held, bought, sold, leased or managed what, and on what terms;
- what somebody did or did not do, knew or did not know, promised, received or paid;
- **every place where one writer says another is wrong, lied, concealed or forgot.** These matter most.
  So does a writer's account of their own earlier conduct.

Leave out: courtesies, weather, health remarks with no bearing, requests and plans with no fact in them,
spellings, facts about people who only pass by.

At most about **6 claims a document**, the weightiest; a short note may give none. A long document that
is full of facts may give up to 12.

## Rules

- **Never make anything up.** Every claim rests on words you have read in the chunk. If a word is
  doubtful or a sentence unclear, leave the claim out or say "unclear" in the claim.
- Keep figures exactly as written. Do not convert, add up or correct.
- `quote` is copied **letter for letter** from the text (old spelling, mistakes and all), one unbroken
  stretch of about 5 to 25 words that carries the fact. A script rejects any quote not found.
- `claim` is one plain English sentence: who says what, with the figure or date. Use names, not "he".
- Read the whole chunk, in parts of about 400 lines. Each document begins with a line
  `=== uid | dated | from | to | place ===`.

## Output

One JSON object a line, appended to the output file you were given:

    {"uid":"oe1bu9454-5","who":"Triebenfeld","subject":"Zagórów and Trąbczyn","topic":"sale","date_of_fact":"1805","claim":"...","stance":"asserts","reports_whom":"","quote":"..."}

- `who`: the person making the statement (the writer; or "website"/the author for literature).
- `subject`: what it is about. Use these spellings where one fits, so that claims group together:
  `Hohenlohe`, `Triebenfeld`, `Zagórów and Trąbczyn`, `Kamień`, `Schlawentzitz and the Silesian majorat`,
  `Other estates: <name>`, `Cosmar`, `Debt to <creditor>`, `<person's surname>`.
- `topic`: one of `grant`, `sale`, `purchase`, `debt`, `payment`, `value`, `revenue`, `management`,
  `lawsuit`, `official-decision`, `conduct`, `knowledge`, `travel`, `office`, `family`, `death`, `other`.
- `date_of_fact`: `YYYY` or `YYYY-MM-DD` when the text gives it, else "".
- `stance`: `asserts`, `reports` (from someone else, named in `reports_whom`), `disputes` (says another
  is wrong; name them in `reports_whom`) or `denies`.

**Write the file as you go**: after every 4 or 5 documents append their claims (the run may be cut off).
Write with the Write tool or a Bash script file; do not use a heredoc that holds a backslash. Write only
to your output file; commit nothing. When done, reply with the number of claims, the last uid you read,
and anything you could not read, in three lines at most.
