# Rounding loop: one chapter's answers per round

Repo `As-Math-`. Work on **your session's own branch** (call it `$B`; `git branch --show-current`). Each round does exactly **one** chapter, then stops. The goal: every approximate answer from "## Answer key" to the end of the note is correct to its stated accuracy, and no working rounds a value early in a way that changes the final answer.

## Budget rules (follow strictly)
- Use no subagents, Agent tool, Explore, WebSearch or plan mode. Work directly in this conversation.
- Never print raw SVG. Strip `<figure>…</figure>` blocks before printing anything.
- Edit with a small `python3` script saved in the scratchpad and run from there: each old string must occur exactly once (assert it). Never rewrite a whole note.
- Keep command output short. Don't summarise between steps. The final message is at most 6 lines.

## Steps
1. **Pick.** `git pull -q origin $B`, then take the first `todo` row in `reports/rounding-progress.md`. If no row says `todo`, reply `ALL DONE` and end the loop.
2. **List.** From "## Answer key" to the end of the note (figures removed), print every line that contains `\approx` or a decimal answer, with its line number. Work through them in batches.
3. **Recompute** each approximate answer in `python3 -I` from the question's own data, at full precision (g = 10 in Mechanics). For each one, decide:
   - **correct**: the final answer matches the full-precision value at its stated accuracy (3 s.f. by default, 1 d.p. for angles in degrees, or whatever the question asks for);
   - **error**: the final answer is wrong at that accuracy. The usual cause is an intermediate value rounded too early. Fix the final answer and every later value that depends on it, including part (b) answers built on part (a);
   - **tidy**: the final answer is right, but the working shows a rounded value carried forward with a visible mismatch (for example `1.41` used where the next number needs `1.4118`). Write the intermediate as `1.4118\ldots` or use the exact fraction. Don't touch working that is simply rounded for display.
   Also check that the stated accuracy is reasonable: a final answer printed to 4 or more significant figures with no reason should be given to 3 s.f.
4. **Fix** with one scratchpad script per round. Where a value also appears in a figure caption, a question-type workflow or the spaced-recall text, fix it there too: `grep -n` for the old value before finishing.
5. **Check.** `python3 scripts/check_figures.py <note> scripts/<expect file> | tail -1` must report all checks passed. If a fix changes a value a figure draws, update `scripts/figures_*.py` and `scripts/expect_*.py` to match, then re-apply the figures.
6. **Build** only the page you touched:
   - pure: `python3 scripts/convert_to_html.py | tail -2 && python3 scripts/assemble_html.py | tail -1`
   - mech: `python3 scripts/convert_mechanics_html.py | tail -2 && python3 scripts/assemble_mechanics_html.py | tail -1`

   Confirm 0 failed workflow diagrams.
7. **Render check** with Playwright (Chromium preinstalled; never run `playwright install`): 0 `mjx-merror` elements and no `$` or `\frac` left in visible text.
8. **Record.**
   - Update the chapter's row in `reports/rounding-progress.md`: status `done`, and the checked, errors and tidied counts, plus the figure checks passed. If you are blocked after a real attempt, set it to `blocked: <reason>`.
   - Append one line to the "Rounding rounds" list at the end of `reports/clarity-loop-report.md`: the chapter, how many answers were checked, and each error as "where: old → new".
9. **Ship.** `git add -A && git commit` with the message `Check rounding in <topic> answers`, ending with the attribution lines from your system reminder. Then `git push -u origin $B`, retrying up to 4 times with backoff only on network errors.
10. **Reply** in at most 6 lines: the chapter, answers checked, errors fixed (old → new), tidied count, checks passed, and the next row.
