# Breakdown loop: one note's dense paragraphs per round

Repo `As-Math-`. Work on **your session's own branch** (call it `$B`; `git branch --show-current`). Each round does exactly **one** note, then stops. The goal: no explanation is a wall of text. A student should be able to scan each idea in a few seconds. The maths stays exactly the same.

## Budget rules (follow strictly)
- Use no subagents, Agent tool, Explore, WebSearch or plan mode. Work directly in this conversation.
- Never print raw SVG. Read only the lines the scanner points to (`sed -n 'A,Bp'`).
- Edit with one `python3` script per round, saved in the scratchpad. Each old string must occur exactly once (assert it). Never rewrite a whole note.
- Keep command output short. The final message is at most 6 lines.

## Steps
1. **Pick.** `git pull -q origin $B`, then take the first `todo` row in `reports/breakdown-progress.md`. If none, reply `ALL DONE` and end the loop.
2. **Scan.** `python3 scripts/scan_dense.py <note>`.
3. **Decide** for each hit: break down, or keep. **Keep** transcribed coursebook/past-paper questions (Sample questions bank, practice-set question stems), the Sources note, and paragraphs that are already one simple idea.
4. **Break down** each other paragraph using the pattern in `Mechanics-Paper-4/04-Friction.md` ("The angle of friction" to "The complete range of pulls"):
   - the bold title on its own line, then a blank line;
   - one plain sentence saying what the idea is;
   - facts as a short bullet list (one fact per bullet);
   - a method or derivation as a numbered list (one step per line);
   - the key result or a final formula as display maths `$$...$$` on its own line;
   - a worked number as **Example:** with its own display line;
   - a two-way choice (if A then X, if B then Y) as a small table;
   - short words, no "the former/latter", no long sentence with semicolons.

   Keep every number, symbol, bold key word and citation. Don't add new content.
5. **Check** (if the row has an expect file): `python3 scripts/check_figures.py <note> scripts/<expect> | tail -1` must pass all checks.
6. **Build** only that page:
   - pure: `python3 scripts/convert_to_html.py | tail -2 && python3 scripts/assemble_html.py | tail -1`
   - mech: `python3 scripts/convert_mechanics_html.py | tail -2 && python3 scripts/assemble_mechanics_html.py | tail -1`

   Confirm 0 failed workflow diagrams.
7. **Render check** with Playwright (Chromium preinstalled; never run `playwright install`): 0 `mjx-merror` elements.
8. **Record.** Update the note's row in `reports/breakdown-progress.md`: status `done`, broken down / kept counts, checks passed.
9. **Ship.** `git add -A && git commit -m "Break down dense paragraphs in <topic>"` ending with the attribution lines from your system reminder. `git push -u origin $B`, retrying up to 4 times with backoff on network errors only.
10. **Reply** in at most 6 lines: the note, broken down / kept, checks passed, next row.
