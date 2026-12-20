---
description: Make revision notes + test papers (Set A, Set B) for one chapter
argument-hint: <subject> <chapter no.> [path to chapter PDF / notes] [extra wishes]
---

Make the revision notes page and the two chapter test papers for: **$ARGUMENTS**

Follow `CLAUDE.md` exactly (folder layout, notes design, paper pattern, source format). Steps:

1. **Find the chapter.** Work out the subject folder and chapter number from the arguments. Find
   `<subject>/<NN-…>/`; if it doesn't exist, ask for the exact chapter title and create it with
   `npm run new -- <subject> "<title>" --no-notes`. Read its `title.txt`.
2. **Get the material.** If a file path or pasted notes were given, copy them into `_reference/`
   (`chapter.pdf` for a PDF). Otherwise use what is already in `_reference/`. If there is nothing, stop and
   ask for the chapter PDF or notes. Read all of it, including figure pages and the exercises.
3. **Notes.** Build `<Short>_Revision_Notes.html` from `templates/revision-notes-shell.html`,
   matching `physics/10-sound-waves/Sound_Waves_Revision_Notes.html` in style and depth.
   If the chapter already has a notes page, ask before replacing it.
4. **Papers.** Write `_source/<Short>_Test_SetA.txt` and `_SetB.txt` (40 marks each, no repeats between sets,
   totals checked), build both PDFs into the chapter folder with `tools/papers/build_paper.py`, and look at
   every page. For Maths, ask which format (CBSE sets / JEE sets / full chapter) unless the arguments say.
5. **Track.** Update the chapter's row in `PROGRESS.md` (Finished date, Notes ✓, Tests ✓).
6. **Finish.** Run `npm run build`, then report the files made. Don't commit unless asked.
   No answer key unless asked — if asked, put it in `_keys/`.
