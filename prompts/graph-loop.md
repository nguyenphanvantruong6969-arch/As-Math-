# Graph rollout: one topic per iteration

Repo `As-Math-`. Work on **your session's designated branch** (call it `$B`; `git branch --show-current`). The pilot (P1.1 Quadratics) is done and is the pattern to follow. Each iteration does exactly **one** topic, then stops.

## Budget rules (follow strictly)
- Use no subagents, Agent tool, Explore, WebSearch or plan mode. Work directly in this conversation.
- Don't read whole large files. Use `grep -n` to find what you need, then `sed -n 'A,Bp'` to read only that range. Never re-read a file after editing it.
- Edit with targeted `Edit` calls or `figures_*.py --apply`. Never rewrite a whole note.
- Keep command output short: add `-q`, `| tail -20`, or `> file && grep FAIL file`. Never print raw HTML or full SVG.
- Look at no more than 2 screenshot images per iteration.
- Don't summarise between steps. The final message is at most 6 lines.

## Steps
1. **Pick.** `git pull -q origin $B`, then take the first `todo` row in `reports/graphs-progress.md`. If no row says `todo`, reply `ALL DONE` and end the loop.
2. **Site, as text only.** Fetch `https://revision.examplicity.org/mathematics/9709/<slug>` into the scratchpad. Strip `<style>`, `<script>` and `<svg>`, then tags, with a one-line `python3 -I` command into `<slug>.txt`. Extract three things: the sub-topic headings, a one-line description per diagram (read only the `aria-label`s and captions), and the facts and question patterns. If the slug was already used by an earlier row (M4 and M5 share with M3 and M2, M6 with M1, M9 with M8), reuse the `.txt` and take only the sub-topics that belong to this chapter.
3. **Our note.** Run `grep -n '^#'` on the note to get its structure, and read only the sections you will change.
4. **Gap check.** For each site sub-topic, mark it covered, partly covered or missing in our note. Note any fact where we disagree with the site and settle it by working it out.
5. **Figures.** Copy `scripts/figures_quadratics.py` as the pattern: read its docstring and one figure function only. Write `scripts/figures_<short>.py` and `scripts/expect_<short>.py`.
   - Draw one figure per sub-topic that a picture helps, plus one beside each workflow. Aim for 6–10 figures.
   - Reuse `scripts/svg_graphs.py`. If a topic needs a shape the toolkit lacks (a general function curve, a sector, a force arrow, an inclined plane, a pulley, a piecewise v–t graph), add a **small generic helper** there and don't touch the existing ones.
   - Style through the existing classes in `scripts/study_theme.css`. Add a class only if no existing one fits.
   - Everything must be original. Never copy the site's SVG, coordinates or wording, and use different numbers from the site's examples.
   - Inside a figure, don't leave a blank line and don't use `$`.
6. **Gaps.** Add original concept text, and a workflow only if none fits, for the missing and partly covered sub-topics. Match the note's existing style. Add one link to the site guide under Further reading.
7. **Check.** Run `python3 scripts/check_figures.py <note> scripts/expect_<short>.py > /tmp/c.txt; tail -3 /tmp/c.txt`. If `check_figures.py` can't express a needed check, such as an arrow's angle, add a minimal new check kind; don't rewrite the script. Fix everything until the checks pass.
8. **Build** only the page you touched:
   - pure: `python3 scripts/convert_to_html.py && python3 scripts/assemble_html.py`
   - mech: `python3 scripts/convert_mechanics_html.py && python3 scripts/assemble_mechanics_html.py`

   Pipe both through `| tail -5` and confirm the flowchart report shows 0 failures. Run `pip install -q -r scripts/requirements.txt` only if an import fails.
9. **Look.** Use Playwright with Chromium (preinstalled; never run `playwright install`). Make **one** contact-sheet screenshot of the figures' `preview.html` and save it as `reports/<short>-figures.png`. Inspect it, and only if something looks wrong, inspect one close-up. Fix overlaps and clipping.
10. **Record.**
    - Write `reports/<short>-gap-report.md`, at most 50 lines: the coverage table, the figures added, the question patterns mapped to workflows, the discrepancies, and the changed files.
    - Update this topic's row in `reports/graphs-progress.md` to `done` with the figure count and the checks passed. If you are blocked after a real attempt, set it to `blocked: <reason>` instead and move on next time.
11. **Ship.** `git add -A && git commit` with the message `Add N original graphs and fill gaps in <topic>`, ending with the attribution lines from your system reminder. Then `git push -u origin $B`, retrying up to 4 times with backoff only on network errors.
12. **Reply** in at most 6 lines: the topic, the number of figures, the checks passed, the gaps filled, anything uncertain, and the next row.
