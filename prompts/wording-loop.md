# Wording loop: one note's wording per round

Repo `As-Math-`. Work on **your session's own branch** (call it `$B`; `git branch --show-current`). Each round does exactly **one** note, then stops. The goal: a student whose first language is not English can read every sentence once and understand it. The maths stays exactly the same.

## Budget rules (follow strictly)
- Use no subagents, Agent tool, Explore, WebSearch or plan mode. Work directly in this conversation.
- Never print raw SVG. Read only the lines the scanner points to, with a few lines of context (`sed -n 'A,Bp'`).
- Edit with one `python3` script per round, saved in the scratchpad and run from there. Each old string must occur exactly once (assert it). Never rewrite a whole note.
- Keep command output short. Don't summarise between steps. The final message is at most 6 lines.

## Steps
1. **Pick.** `git pull -q origin $B`, then take the first `todo` row in `reports/wording-progress.md`. If no row says `todo`, reply `ALL DONE` and end the loop.
2. **Scan.** `python3 scripts/scan_wording.py <note>`. Then also skim the note's practice-set questions (`grep -n '^\*\*Q'`) for wording that could be read two ways: an unclear direction, a missing unit, "it" with two possible meanings, or an instruction that doesn't say what form the answer should take.
3. **Decide** for each candidate: reword, or keep. Reword when the sentence:
   - is long (about 35 words or more) and does two or more jobs: split it into short sentences, one idea each;
   - uses "former/latter", "respectively", "vice versa", "the above" or "as below": name the thing directly;
   - uses "e.g.", "i.e." or "etc.": write "for example", "that is", or list the items;
   - uses a double negative, a hedge ("quite", "rather", "essentially") or a term the note hasn't explained (for example "monotonic", "injective"): say it plainly, or add a short gloss in brackets;
   - uses a dash chain or brackets inside brackets: break it into sentences.

   Keep a candidate when it is already clear (for example a long sentence that is a simple list). Don't change maths, numbers, question numbering, citations, or anything inside `$...$`. Keep the note's voice and its bold key words. Aim to reword the 6–15 most useful sentences per note, not every candidate.
4. **Fix** with the scratchpad script. Afterwards run the scanner again and note the new candidate count.
5. **Check.** If the row has an expect file: `python3 scripts/check_figures.py <note> scripts/<expect file> | tail -1` must report all checks passed.
6. **Build** only the page you touched:
   - pure: `python3 scripts/convert_to_html.py | tail -2 && python3 scripts/assemble_html.py | tail -1`
   - mech: `python3 scripts/convert_mechanics_html.py | tail -2 && python3 scripts/assemble_mechanics_html.py | tail -1`

   Confirm 0 failed workflow diagrams.
7. **Render check** with Playwright (Chromium preinstalled; never run `playwright install`): 0 `mjx-merror` elements and no `$` or `\frac` left in visible text.
8. **Record.**
   - Update the note's row in `reports/wording-progress.md`: status `done`, the reworded and kept counts, and the figure checks passed. If you are blocked after a real attempt, set it to `blocked: <reason>`.
   - Append one line to the "Wording rounds" list at the end of `reports/clarity-loop-report.md`: the note, how many sentences were reworded, the scanner count before → after, and one example of a change (a few words, before → after).
9. **Ship.** `git add -A && git commit` with the message `Clarify wording in <topic>`, ending with the attribution lines from your system reminder. Then `git push -u origin $B`, retrying up to 4 times with backoff only on network errors.
10. **Reply** in at most 6 lines: the note, the number reworded, scanner count before → after, one example, checks passed, and the next row.
