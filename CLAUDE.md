# Ayush's Class 9 notes site — instructions for Claude

This repo is a static website (GitHub Pages) of **revision notes** and **practice test papers** for
Ayush, CBSE Class 9, new NCERT books (2026-27): *Exploration* (Science), *Ganita Manjari* (Maths),
Social Science, and Artificial Intelligence (Code 417). The home page builds itself from the folders
(`npm run build` → `assets/catalog.js`). See `README.md` for how the site works.

Two slash commands do the regular work (source in `tools/claude-commands/`; install with
`mkdir -p .claude/commands && cp tools/claude-commands/*.md .claude/commands/`):

| Command | What it does |
|---|---|
| `/chapter <subject> <chapter no.> [path to chapter PDF or notes]` | Revision notes page + test papers (Set A and Set B) for one chapter |
| `/weekly-test <subject>` | Mixed test paper for that subject, covering all its available chapters (subject is required) |

Everything below is the house style those commands follow. Follow it for any notes or paper work here,
even without a slash command.

---

## Folder layout

```
<subject>/<NN-chapter-slug>/          NN = NCERT chapter number (Science subjects share one book:
  title.txt                           Physics 4, 6, 7, 10 · Chemistry 5, 8, 9 · Biology 11)
  <Short>_Revision_Notes.html         notes page (shown on the site)
  <Short>_Test_SetA.pdf               test papers (shown on the site)
  <Short>_Test_SetB.pdf
  _reference/                         NOT shown on the site; contents git-ignored (only .gitkeep is committed)
    chapter.pdf                       the actual NCERT chapter (new book)
    chapter-notes.pdf                 notes from elsewhere, if any
    old-ncert-<topic>.pdf             old-book chapter on the same topic (background only)
  _source/                            NOT shown on the site (build skips "_" folders)
    <Short>_Test_SetA.txt             editable source of each paper
weekly-tests/<YYYY-MM-DD>-<subject>/  weekly mixed papers (a "subject" on the site, and shown in each chapter covered)
_keys/                                answer keys — git-ignored, never published
PROGRESS.md                           which chapters are finished / have notes / tests
```

- `<Short>` is 1–3 words from the chapter title, words joined with `_` (e.g. `Sound_Waves`,
  `Price_Puzzle`). The site labels tests from file names, dropping the chapter words, so
  `Sound_Waves_Test_SetA.pdf` shows as **Set A**.
- If the chapter folder does not exist, create it with `npm run new -- <subject> "<Exact title>" --no-notes`.
- Subject folders: `physics`, `chemistry`, `biology`, `maths`, `social-science`, `ai`.

## Source material

The user gives either the **full chapter PDF** or **chapter notes** (pasted, a file, or a photo).
1. Copy it into `<chapter>/_reference/` (NCERT PDF as `chapter.pdf`; other notes as `chapter-notes.pdf`, `notes.md` or the original name).
2. Read **all** of it, including pages with diagrams, tables and the end-of-chapter exercises.
   Read PDFs page by page if needed; look at pages whose figures carry the content.
3. If `_reference/` already holds material for that chapter and nothing new is given, use it. `chapter.pdf` is the
   authority; `old-ncert-*.pdf` follows the previous syllabus, so never rely on it alone.
4. Every fact, number and definition in the notes and papers must come from that material
   (standard background is fine). Never invent figures, dates or data.

## Revision notes page

One self-contained HTML page per chapter, built from `templates/revision-notes-shell.html`
(the same design as every existing notes page — open one, e.g.
`physics/10-sound-waves/Sound_Waves_Revision_Notes.html`, as the model).

Fill the placeholders:
- `{{TITLE}}` → `<Chapter short name> Revision Notes` (this becomes the site card title only if
  there is no `title.txt`)
- `{{H1}}` → full chapter title; `{{INTRO}}` → one line: class, subject, book, chapter number, what it covers
- `{{KEY}}` → unique localStorage key: `sci9-<slug>-done`, `sst9-…`, `math9-…`, `ai9-…`
- `{{BODY}}` → the section cards

Structure:
- **5–8 section cards**, following the chapter's own order:
  `<section class="unit" id="slug" data-title="Short title"><h2><span class="num">01</span>Heading</h2>…`
- Inside a card: short paragraphs with **bold** key words; `<div class="tablewrap"><table>` for
  comparisons; `<div class="formula">` for formulas, `<div class="formula text">` for a definition to
  memorise (optional `<small>` line); `<div class="example"><strong>Example.</strong> …</div>` for worked
  examples (use the chapter's own examples); `<ol class="timeline"><li><b>date</b>event</li></ol>` for
  sequences; simple inline `<svg>` figures where a diagram really helps (classes `stroke`, `acc`, `accfill`).
- Every card ends with a **Quick check**: 4–8 questions, each
  `<details><summary>Show answer</summary><div class="ans">…</div></details>`. Mark higher-order
  (HOTS / case-based) questions with `<span class="star">★</span>`. Then the button row:
  `<div class="done-row"><button class="done-btn" type="button" aria-pressed="false">Mark section complete</button><span>Got all N right?</span></div>`
- Last card: `id="traps"`, `<span class="num">✓</span>Common mistakes to avoid`, 7–10 bullets each
  starting with a bold rule.
- Real symbols and `<sup>`/`<sub>`: m s<sup>−1</sup>, ×, →, ½, ₹. Answers must be unambiguous.
- For Maths, "★" means JEE-foundation level if the user asks for JEE-style work; otherwise CBSE HOTS.

Check: `<section>`/`</section>` and `<details>`/`</details>` counts match; open the page in a browser
(`npm run preview`) and confirm the progress bar and buttons work.

## Chapter test papers

**Two sets (A and B) per chapter, 40 marks, 1½ hours, one PDF each. No answers, hints or keys inside.**

Pattern for subjects **without map work** (Science, Political Science, Economics, AI):

| Section | Questions | Marks |
|---|---|---|
| A – MCQ (include 1 assertion–reason, 1 match-the-columns) | 1–8 | 8 × 1 = 8 |
| B – Very short answer (~40 words) | 9–11 | 3 × 2 = 6 |
| C – Short answer (~60 words) | 12–15 | 4 × 3 = 12 |
| D – Long answer (~120 words) | 16–17 | 2 × 5 = 10 |
| E – Case-based (passage + 1 + 1 + 2) | 18 | 4 |

History and Geography chapters with map work: Section C has 3 questions (12–14), Section E is Q17,
and add **Section F – Map** (Q18, 3 marks: locate and label on an outline map of India, plus a
"for visually impaired candidates" alternative).

**Maths** has its own past formats (see `maths/12-quadrilaterals/`): CBSE Set 1/2, JEE Set 1/2 and a
Full Chapter Test. Unless the user says which, ask; then open the latest Maths PDFs of that kind and
match their layout and difficulty.

Rules:
- Every question answerable from the chapter; one clear answer each. Science papers: about 40% numericals
  where the chapter has formulas, with values that give clean answers; say which constants to use.
- Internal choice (**OR**) on some questions in B, C and D.
- Case passages in your own words (never copied); scenarios use made-up names and places.
- Set A and Set B must not repeat questions. Questions may be adapted from the chapter's
  exercises, but don't copy them word for word.
- Check the total is exactly 40 for each set before building.

### Test paper source format

Write `_source/<Short>_Test_SetA.txt`, then build:

```bash
python3 tools/papers/build_paper.py <chapter>/_source/<Short>_Test_SetA.txt --out <chapter>/<Short>_Test_SetA.pdf
```
(one-time setup: `pip3 install reportlab`; fonts are bundled)

```
@header CLASS IX – SCIENCE            (or – SOCIAL SCIENCE / – MATHEMATICS / – ARTIFICIAL INTELLIGENCE)
@kind Chapter Test                    (Weekly Mixed Test for weekly papers)
@subject Physics
@chapter Sound Waves: Characteristics and Applications
@set A                                (weekly papers: `@date 20 December 2026` instead)
@time 1½ hours                        (optional, default 1½ hours)
@marks 40                             (optional, default 40)
@instructions First ;; Second ;; Third
## SECTION A – Multiple Choice Questions (8 × 1 = 8)
Q 1|Question text [1]
O option a|option b|option c|option d
Q 7|**Assertion (A):** … // **Reason (R):** … [1]
T Column I|Column II                  (table; first row is the header)
T P. Pitch|1. Amplitude
P Case passage in a shaded box
L (i) Sub-question or continuation line [1]
OR
L Alternative question [3]
N Italic note line
```
` // ` = line break, `**bold**`, `*italic*`; every `[n]` is bolded. Put the total for a multi-part
question as a single `[5]` at the end of the question.

After building, look at every page (render with `pdftoppm -r 60 -png file.pdf page` if poppler is
installed, or read the PDF): options not cramped, no section heading or OR stranded at a page bottom.

Answer keys only when asked ("key", "solutions"): write them to `_keys/<subject>/<Short>_Key_SetA.md`
(or build a PDF there). `_keys/` is git-ignored so Ayush can't see them on the site.

## Weekly mixed test

Built by `/weekly-test <subject>`. Rules:
- **Subject name is mandatory.** If no subject is given, ask which one and wait; don't start, guess, or make
  papers for every subject. Subjects: Maths, Science (physics + chemistry + biology together), Physics,
  Chemistry, Biology, Social Science, AI.
- **Which chapters:** mix **all available chapters of that subject** — every row in `PROGRESS.md` with a
  *Finished* entry (a date or "before tracker") or Notes/Tests ✓. Leave chapters out only if the user asks.
- **One paper** for the subject named (one each if the user names several).
- **Pattern:** the same 40-mark pattern as chapter tests (Maths: the CBSE pattern of its past papers).
  Spread marks across all the chapters; with many chapters, each gets at least one question somewhere
  in the paper, leaning a little towards recently finished ones. Each week's paper must use new
  questions (check earlier `weekly-tests/*/_source/`). Label each question's chapter only in the key.
- New questions — don't reuse questions from that chapter's Set A/B.
- Output: `weekly-tests/<YYYY-MM-DD>-<subject>/` with `title.txt` = `Week of <d Mon> – <d Mon YYYY>: <Subject>`,
  `Weekly_<Subject>_Test_<YYYY-MM-DD>.pdf`, the `.txt` source in `_source/`, and `chapters.txt`: the folder of every
  chapter covered, one per line (e.g. `maths/15-circles`). The build uses it to list the paper, with its date, under
  **Weekly tests** in each of those chapters. Never copy the PDF into chapter folders.
  A second paper on the same day: folder `<YYYY-MM-DD>-<subject>-test2/`, file `…_Test_<YYYY-MM-DD>_Test2.pdf`,
  `@date <d Month YYYY> · Test 2`, and `(Test 2)` at the end of `title.txt`. The site labels it "Weekly Test 2 – <date>".
- **Maths is Class 9 syllabus only:** no question may need trigonometry or 30°–60°–90° side ratios.
  In the source use `@kind Weekly Mixed Test`, `@date <d Month YYYY>` (instead of `@set`) and
  `@chapter` = the chapter names joined with ", ".
- Then fill the *Weekly test* column in `PROGRESS.md` for those chapters and add a row to its *Weekly tests* table.

## PROGRESS.md

The chapter tracker. Keep it up to date whenever you add notes, tests or a weekly paper:
- **Finished**: the date the chapter was finished in class. Use the date the user gives; if they say
  nothing, use today's date when they ask for its notes/tests, and mention that you did.
- **Notes / Tests / Weekly test**: ✓ or the weekly folder date.

## Finishing a task

1. `npm run build` (updates the site menu) and check the chapter shows notes and tests.
2. Show the user what was made, with paths.
3. **Don't commit or push unless asked.** When asked:
   `git add -A && git commit -m "Add <Chapter> (<Subject> Ch N): notes and tests" && git push`
   (the GitHub Action rebuilds the menu after a push anyway).
