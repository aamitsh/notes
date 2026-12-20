---
description: Make the weekly mixed test for one subject, mixing all its available chapters (subject name required)
argument-hint: <subject> (maths | science | physics | chemistry | biology | social science | ai)
---

Make this week's mixed test paper for the subject: **$ARGUMENTS**

Follow the "Weekly mixed test" rules in `CLAUDE.md`. Steps:

0. **Subject name is mandatory.** If the line above names no subject, stop: don't read material, write or
   build anything. Ask "Which subject?" and list the subjects that have available chapters in `PROGRESS.md`.
   Never guess the subject or make papers for all subjects by default. Start only once a subject is given.
1. **Pick chapters.** Read `PROGRESS.md` and take **every available chapter of that subject**: any row with a
   *Finished* entry (a date or "before tracker") or with Notes/Tests ✓. `science` means Physics + Chemistry +
   Biology together. Leave chapters out only if the user asks. Show the list, then carry on. If the subject
   has no available chapters, say so and stop.
2. **Read the material** for each chapter: its `_reference/` files first, then its notes page.
   Look at its Set A/B sources so you don't repeat those questions.
3. **Write one paper for the subject** (40 marks, 1½ hours, the chapter-test pattern). Mix questions from all the
   chapters through every section; give each chapter at least one question and lean a little
   towards recently finished chapters. Make the questions different from earlier weekly papers (check
   `weekly-tests/*/_source/`). Source: `weekly-tests/<today>-<subject>/_source/Weekly_<Subject>_Test_<today>.txt`
   with `@kind Weekly Mixed Test`. Check the total is 40, build the PDF next to it, add `title.txt` and `chapters.txt`,
   and look at every page.
4. **Track.** In `PROGRESS.md`, put the weekly folder date in the *Weekly test* column for each chapter used, and add a row to the *Weekly tests* table.
5. **Finish.** `npm run build`, report what was made. Don't commit unless asked; key only if asked (in `_keys/`).
