# PROPOSED, NOT ADOPTED: Price grade v2 (revises section 5D of the v0.23 draft)

Live method is still v0.22. Nothing here changes a probability or its caps.

## Every graded pick shows two separate lines
1. **Does it make money?** EV = probability x multiplier - 1. Only EV above 0 is a yes. v0.22's leg gate is unchanged: a "no" is never labeled PLAY.
2. **Is the price good for this app?** share = app multiplier x vig-free market probability.

| Letter | Share of fair | Meaning | How often (150 captures) |
|---|---|---|---|
| A | 0.947 or more | unusually good price | top 10% |
| B | 0.940 to 0.947 | better than usual | next 15% |
| C | 0.922 to 0.940 | normal | middle half |
| D | 0.913 to 0.922 | worse than usual | next 15% |
| F | under 0.913 | bad price | bottom 10% |

Cut-offs are rounded percentiles, so the "how often" column is approximate.

## Changes from the first draft
- The letter uses the **market** probability only. Our own lean is shown beside it as EV and never changes the letter (under 36.5 went A on a 0.1 point lean tonight).
- No PLAY / PLAY SMALL action labels for negative-EV picks. This removes the clash with v0.22 and needs no change to the leg gate.
- The per-pick bands 97/94/90/85 are dropped: with real prices, no pick in 150 reached 97%.
- Cost in dollars per $10 is always printed beside the letter. For tickets the letter is the price **per pick** (share^(1/n)), so a well-priced 6-pick can be an A and still cost $2 per $10.
- Moneylines use the lower of the multiplicative and power devig for each side.
- Ties: PrizePicks' page gives Team Picks two outcomes, correct or incorrect (opened Dec 21). Treat an exact-number spread or a tie as a loss until a real settlement shows otherwise.

## Size rule (unchanged idea)
Show as built, fewer legs, and the best single, with cost per $10 and hit rate. Do not estimate a shorter ticket's payout from singles (see study): read it in the app.

## the user's play rule (Dec 21, voice call)
A or B price grade: the user plays it, even when EV is slightly negative. This replaces "No PLAY labels for negative-EV picks" above: label A and B as "PLAY (your rule)". Not yet written into the live master prompt.
