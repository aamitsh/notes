---
description: Make the weekly mixed test covering every chapter finished so far
argument-hint: [subject group…] [only: chapters…] [since YYYY-MM-DD]
---

Make this week's mixed test paper(s) covering all finished chapters. Arguments (all optional): **$ARGUMENTS**

Follow the "Weekly mixed test" rules in `CLAUDE.md`. Steps:

1. **Pick chapters.** Read `PROGRESS.md`. Take **every chapter that is done** — any row with a *Finished*
   entry (a date or "before tracker") or with Notes/Tests ✓ — limited to the subject groups named.
   Only if the arguments say `only:` (a list of chapters) or `since <date>`, narrow the list to those. Show the list grouped as Science / Maths / Social Science / AI. If the list is empty,
   say so and ask which chapters to use.
2. **Read the material** for each chapter: its `_reference/` files first, then its notes page.
   Look at its Set A/B sources so you don't repeat those questions.
3. **Write one paper per group** (40 marks, 1½ hours, the chapter-test pattern). Spread marks across all the
   chapters; with many chapters, give each at least one question somewhere in the paper and lean a little
   towards recently finished chapters. Make the questions different from earlier weekly papers (check
   `weekly-tests/*/_source/`). Source: `weekly-tests/<today>-<group>/_source/Weekly_<Group>_Test.txt`
   with `@kind Weekly Mixed Test`. Check the total is 40, build the PDF next to it, add `title.txt` and `chapters.txt`,
   and look at every page.
4. **Track.** In `PROGRESS.md`, put the weekly folder date in the *Weekly test* column for each chapter used, and add a row to the *Weekly tests* table.
5. **Finish.** `npm run build`, report what was made. Don't commit unless asked; key only if asked (in `_keys/`).
