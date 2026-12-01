# Clarity loop: one chapter's worked examples per round

Repo `As-Math-`. Work on **your session's own branch** (call it `$B`; `git branch --show-current`). Each round does exactly **one** chapter, then stops. The goal is that a student can follow every line of every worked example without guessing why it is true.

## Budget rules (follow strictly)
- Use no subagents, Agent tool, Explore, WebSearch or plan mode. Work directly in this conversation.
- Don't read whole notes. Use `grep -n '^##\|^### '` to find the "Worked examples" section, then `sed -n 'A,Bp'` to read only that section. Skip `<figure>` blocks: never print raw SVG.
- Edit with a short `python3` replace script that asserts each old string occurs exactly once. Never rewrite a whole note. Never re-read a file after editing it.
- Keep command output short (`| tail -5`, `> file && grep FAIL file`).
- Don't summarise between steps. The final message is at most 6 lines.

## Steps
1. **Pick.** `git pull -q origin $B`, then take the first `todo` row in `reports/clarity-progress.md`. If no row says `todo`, reply `ALL DONE` and end the loop.
2. **Read** that note's "Worked examples" section only.
3. **Find gaps.** For each example, list the lines where a student would ask "why?" Look for:
   - a step that uses a rule, identity or formula without naming it (for example the discriminant condition, the chain rule, or resolving perpendicular to the plane);
   - a jump that skips an algebra or arithmetic step a weaker student could not do in their head;
   - a choice made without a reason: which root to reject, which direction is positive, which equation to use, why friction acts that way;
   - a final answer with no stated accuracy, no units, or no check that it answers what was asked.

   Ignore lines that are already clear. Don't add padding.
4. **Verify** every number in the section with `python3 -I` (install `sympy` with pip only if the import fails). A wrong number or statement is the most important thing to fix: correct it and count it under "Errors".
5. **Fix.** Add the missing reason as a short clause or one extra line, in the note's existing style: plain words, `$...$` maths, $g=10$ in Mechanics. Keep each example's structure and numbering. Aim for the 3–10 most useful fixes per chapter, not dozens.
6. **Check.** Run `python3 scripts/check_figures.py <note> scripts/<expect file> > $SCRATCH/c.txt; grep FAIL $SCRATCH/c.txt; tail -1 $SCRATCH/c.txt`. It must pass.
7. **Build** only the page you touched:
   - pure: `python3 scripts/convert_to_html.py | tail -2 && python3 scripts/assemble_html.py | tail -1`
   - mech: `python3 scripts/convert_mechanics_html.py | tail -2 && python3 scripts/assemble_mechanics_html.py | tail -1`

   Confirm the workflow report shows 0 failed. Run `pip install -q -r scripts/requirements.txt` only if an import fails.
8. **Render check.** Load the built page in Playwright (Chromium is preinstalled; never run `playwright install`) and confirm there are 0 `mjx-merror` elements and no `$` or `\frac` left in visible text. No screenshot is needed unless something fails.
9. **Record.**
   - Update this chapter's row in `reports/clarity-progress.md` to `done`, with the fix count, the error count and the figure checks passed. If you are blocked after a real attempt, set it to `blocked: <reason>` instead and move on next round.
   - Append one line to the "Worked-example rounds" list at the end of `reports/clarity-loop-report.md`: the chapter, the fixes as a few words each, and any errors corrected.
10. **Ship.** `git add -A && git commit` with the message `Clarify worked examples in <topic>`, ending with the attribution lines from your system reminder. Then `git push -u origin $B`, retrying up to 4 times with backoff only on network errors.
11. **Reply** in at most 6 lines: the chapter, the number of fixes, any errors found, the checks passed, and the next row.
