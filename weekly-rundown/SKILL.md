---
name: weekly-rundown
description: Full game-by-game NFL rundown for the current (or a named) week, in bullet points, with every stat ranked and explained, plus charts (slate overview and one matchup/price chart per game). Use whenever the user asks for "this week's rundown", "give me the rundown", "rundown for week N", "run the rundown", "all the games this week with all the stats", or anything similar. Info plus one best bet per game (ML, spread or total), logged as a graded-not-played leg. No ticket building. Typed as /weekly-rundown (optionally with a week number).
---

# Weekly rundown (method v0.21)

the user wants one command that produces the full Week-N rundown without having to spell it out. The model output is `04_Research/Week11/04_Full_Rundown_Nov21.md`: match its structure, depth and tone exactly. Every game gets tons of bullets, every number gets context (rank out of 32, league average, what it means), and nothing gets left out.

This is **information plus one best bet per game** (v0.21 method). Everything else is information: no tickets, no multipliers, no value grades. The best bet is the one place a probability appears, so it follows the `nfl-parlay-model` rule that any probability is a grade: a range, a `G<week>` row in `parlay_legs.csv` and the saved rundown file, all in the same turn (Step 4, item 11 and Step 5). If the user then asks to grade a ticket or leg, switch to the `nfl-parlay-model` skill.

**3-Tier Pipeline (v0.20, Section 3A):** Run Step 1 (`build_rundown.py`, `make_charts.py`, and one `get_injuries` pull) once so PropLine/EndzoneAPI calls are never duplicated; fan out Step 2 & Step 3 page pulls across parallel `nfl-scout` subagents (`haiku` / `flash_lite`) saving into `04_Research/Week<N>/_staging/raw/`; run `nfl-filter` (`sonnet` / `flash`) to audit and compile `04_Research/Week<N>/_staging/filtered/briefing_wk<N>_rundown_<ts>.md`; then write Step 4 (`NN_Full_Rundown_<Mon><DD>.md`) as Lead Analyst (`Opus` / `pro`).

## Step 0. Context (read, don't skip)
1. `00_PROJECT_CONTEXT.md` ("Where things stand") and the latest `08_Weekly_Reviews/Week*_Review.md`, especially the next-week watchlist (section 8). Every watchlist item must show up in the rundown.
2. Any files already in `04_Research/Week<N>/` (earlier scans, single-game write-ups). Reuse facts that are still current, and say what changed.

## Step 1. Pull the data (one script, about 1-2 minutes)
From the project folder:
```
.venv\Scripts\python.exe -I -X utf8 02_Tools\weekly_rundown\build_rundown.py
```
- No `--week` = auto: the earliest week with 3+ games still to play. If the user names a week, pass `--week N`.
- If a lines file from today already exists for that week and nothing has moved, use `--skip-odds` to save PropLine calls (it reuses today's file).
- PropLine budget: the script uses 1 + (number of games) calls. Stay under 100 a day.

It writes:
- `04_Research/Data/week<N>_propline_lines_<mondd>.csv`: every book, main and alternate lines.
- `04_Research/Data/week<N>_team_stats_<mondd>.csv`: records, Pythagorean, last 4, ATS, overs, EPA, success, pace, explosive rate, sacks, turnovers, red zone, with a `_rk` rank column for each.
- `04_Research/Week<N>/rundown_facts_<mondd>.json`: everything per game. Market (core-three vig-free prices, lines by book, moneylines, the PrizePicks number each side needs for 55.2%), the previous pull for movement, weather (NWS hourly plus daily wording; Open-Meteo abroad), kickoff (ET), venue, roof, surface, divisional, rest, both teams' stats, and league averages.

Read the facts JSON with Python, not by eye. Notes on the fields:
- `spread_home` is the home team's line (negative = home favored).
- `needs.home` is in the home team's view, `needs.away` in the away team's view.
- `luck` = win % minus Pythagorean; ±0.15 or more is a flag.
- Ranks: 1 = best. For points allowed, sacks taken, turnovers given and seconds per play, 1 is the lowest.

## Step 1b. Make the charts (about 30 seconds, no API calls)
```
.venv\Scripts\python.exe -I -X utf8 02_Tools\weekly_rundown\make_charts.py --week N
```
It reads the newest facts file for that week and writes PNGs to `04_Research/Week<N>/charts_<mondd>/`, then prints the markdown image line for each one:

**Slate charts:**
- `00_market_favorites.png`: each favorite's win %, in kickoff order. A tick marks the previous pull.
- `01_line_movement.png`: spread before and now, with key numbers 3 and 7 marked. Only made when there's a previous pull.
- `02_efficiency_map.png`: offense EPA against defense EPA for every team playing, split into four labeled quadrants.
- `03_luck_check.png`: Pythagorean vs actual win %, with gaps of 15+ points labeled.

**One chart per game:** `gNN_<AWAY>_<HOME>.png`. It has four panels:
- 13 stat ranks for both teams (away is blue, home is orange).
- The away team's cover % at every spread number, with the 55.2% line and the market point.
- The over % at every total, with both break-even lines.
- Game-window wind with the 15 mph rule and rain %. Domes just say so.

Look at a couple of the PNGs (Read the image) before using them: check for overlapping labels and empty panels. If a chart is broken, fix `make_charts.py` rather than dropping the chart.

## Step 2. Injuries (EndzoneAPI MCP)
- `get_injuries` for the season and week, all teams. It costs 2 credits; the output is large, so parse the saved file with Python.
- List Out / Doubtful / Questionable players with injury and practice status. Flag starters, QBs and kickers.
- Say which report it is (Wed / Thu / Fri / Sat) and when the next one posts.
- Report credits used. Budget: about 100 a week, stop at 50 left in the month.
- If a QB or key player's status is unclear, `get_depth_chart` (2 credits) for that team only.

## Step 3. QBs and the news that matters (opened pages only)
- Confirm both starting QBs for every game. A QB who isn't on the report and started last week counts as confirmed. Anything else (QB questionable, a QB change, a rookie start) needs an opened team or beat page. Use the `web-fetch` agent or WebFetch, never a search snippet.
- Explain any line move of 1.5+ points since the last pull, or any move across 3 or 7. If the cause can't be found on an opened page, write "cause not confirmed".
- Team context from beat writers where time allows. Note which teams have none.

## Step 4. Write the rundown
Save as `04_Research/Week<N>/NN_Full_Rundown_<Mon><DD>.md`, where NN is the next number in that folder. Title: `# Week N full rundown, every game — <Day Mon DD, YYYY, time ET>`.

Top of the file:
- **How to read the numbers:** ranks out of 32, the league averages from the JSON, EPA scale, Pythagorean, vig-free, "PrizePicks needs", sources, and "This is information, not picks."
- Results of any games already played this week (from nflverse), and a rest note: byes last week, short or long rest.

Next comes **"## The slate in charts"**: embed the slate PNGs with relative paths, `![Who the market favors](charts_<mondd>/00_market_favorites.png)`. Put one plain sentence under each: how to read it and the one thing it shows this week (for example "Denver's 7-2 is the biggest gap above its points").

Then **one section per game in kickoff order**. Embed that game's chart right after the bold kickoff/venue line, with one sentence on how to read it ("Dots further right are better ranks. The lower panels show the price at every PrizePicks number; anything above the dashed 55.2% line clears break-even.").

For each game: `## N. Away Team (W-L) @ Home Team (W-L)`, then a bold line with kickoff ET, venue and city, roof and surface, divisional Y/N (plus neutral site, flexed, international). Under it, these bold sub-headers, each with several bullets:
1. **The betting market:** spread by book and the vig-free cover %; total and over %; favorite's moneyline %; movement since the last pull (and why, or "not confirmed"); the PrizePicks numbers each side and each total side needs.
2. **Quarterbacks:** both starters, how they were confirmed, backups, recent QB history and notable numbers.
3. **Injuries that matter:** out, doubtful and questionable for both teams, and why each one matters.
4. **Weather:** temperature, rain %, wind and gusts, the NWS wording, whether the 15+ mph wind or 50%+ rain rule applies, and whether it changed since the line was set. Domes: one line.
5. **Records and form:** overall, home and away splits, last 4 with point differential, last game's result, ATS, overs, Pythagorean vs actual with REGRESSION UP or DOWN flags.
6. **Scoring:** points for and against per game, with ranks.
7. **Efficiency:** EPA per play and success rate, offense and defense, with ranks.
8. **Pace and explosive plays:** plays per game and neutral seconds per play with ranks; explosive rate for each offense against the other team's defense.
9. **Turnovers, sacks, red zone:** each with ranks and what the matchup means.
10. **What it all means:** 4-6 bullets. What the market expects and why, the case for each side, what's already priced in, what to watch at the lock recheck, and which PrizePicks hook would matter.
11. **Best bet:** exactly one per game, always the last thing in the game's section. It is one side of one market: a moneyline, a spread side or a total side (over or under), with the exact number. Format, one bold-labeled bullet each:
    - **Pick:** e.g. `NYG +7.5 (spread)`, `DET ML`, `WAS/TEN under 42.5`.
    - **Market and price:** consensus number from the core three books (DK, FD, Pinnacle) and the vig-free % at that number (this is MPP when the PrizePicks number is unknown). Name the books.
    - **My range:** `X% to Y%`, no wider than 6 points. It starts at MPP and may move only for named reasons: +/-2 on coin-flip legs (MPP 45-60%), +/-4 only with confirmed post-line news read on an opened page (a snippet or relayed report gets no credit; a weather credit from a forecast 12+ hours old is provisional and says so). The range must contain MPP unless that news exception applies. Show `Model vs MPP: +X / -X pts`.
    - **Game Grade and confidence:** the probability-only letter (A+ 80%+, A 70-79, B 60-69, C 50-59, D 40-49, F under 40) and H/M/L data quality. Say plainly when it is a coin flip.
    - **Why this one:** two bullets, specific numbers from this game's section above.
    - **What kills it:** one line (QB status, wind, the hook, a late scratch).
    - **Brutality check:** the strongest argument against it in one or two sentences, and whether the case survives, is weakened or is dismantled. If it is dismantled, say so and still name the pick, labeled `weak best bet`.
    - **Value note:** `PrizePicks number not known; value grade needs the app multiplier.` Never invent a multiplier or a PrizePicks line (the leg is `PP line ASSUMED = book line`).
    How to choose among ML, spread and total: pick the market where the named reasons beat the market price by the most and the case against is weakest. Do not default to the most likely winner: a heavy favorite's moneyline is the highest probability but usually the worst price, so it only wins here if nothing else in the game has a better case. If nothing beats the market by 1 point, write `No real edge: best bet sits on the market price` and still name the closest-to-fair, lowest-risk side. Don't add a pick the data doesn't support just to fill the slot.

Writing rules:
- Plain English. Every number gets context, like "11.2% (4th)" or "vs the 9.3% league average".
- Times in ET. Label sources and dates.
- No snippets as data. Keep each game self-contained.
- Best bets use the game's own data only: a QB or injury fact that was not read on an opened page gets zero credit, and a pull stamped after kickoff is never used (in-play guard). If a game has already started, say so and write `Best bet: none, game already started`.
- After the last game, add a short **"Best bets at a glance"** table (game, pick, market %, my range, Game Grade, confidence) so the whole slate can be read in one place.
- End with **"Not covered yet"**: missing beat-writer context, unconfirmed causes, reports still to come, and PrizePicks numbers not yet known.

## Step 5. Deliver and keep the folder current
1. Send the file with SendUserFile (display: render), plus the slate chart PNGs, so they show on the user's phone too. In chat, give a short summary: the biggest line moves, QB and injury news, weather flags, luck flags, the most valuable hooks, and the best-bets table.
2. Add the new data files to `04_Research/Data/README_data.md` if their layout is new. Normally it isn't, so add one line per file.
3. **Log the best bets (required, same turn):** append one row per best bet to `03_Ticket_Log/parlay_legs.csv` with ticket ID `G<week>`, Played? = N, Claude low/high from the range, confidence, weather checked, market type, MPP when graded, PrizePicks line `<book line> (assumed)`, and the pull time (ET) in the notes. Back up the CSV first and keep its column order. Skip any game that had already started. These rows are graded in the Tuesday review like any other graded-not-played leg and never count in ticket totals. Mention the count logged in the chat summary.
4. Update `00_PROJECT_CONTEXT.md` ("Where things stand") with one short block: the file, the key changes, and API use.
5. Report usage: PropLine calls (the script prints the daily counter) and EndzoneAPI credits.
6. Offer the next step: grading the PrizePicks board once the user sends screenshots.
