"""Build master prompt v1.7 from v1.6 (Week 13 audit edits 1-2, approved by the user Dec 2 2026).
Edit 1: Section 7 Pythagorean flag is context only, even with EPA agreement. Edit 2: Section 13C records CLV for every graded leg.
Run from 01_Master_Prompt/. Writes v1.7 SKILL + Gemini copies and installs the SKILL in both skill folders."""
import os, shutil

PY_OLD = ("A Pythagorean flag by itself is **context, not a named reason** (Section 5): it cannot move a probability, lower a grade, "
          "or drop a leg unless the team's garbage-time-filtered EPA margin (CFBD) also says its record is ahead of (DOWN) or behind (UP) its play. "
          "Without that agreement, print the flag and lower data confidence one step only.")
PY_NEW = ("A Pythagorean flag is **context only** (Tier 3), even when CFBD's garbage-time-filtered EPA margin agrees with it. "
          "Print the flag and the EPA-margin rank next to it; never move a probability, cut or raise a grade, or drop a leg because of it.")
CLV_OLD = "4. **Hit / Miss / Push Verdict** across liked outcomes and grade tiers."
CLV_NEW = CLV_OLD + ("\n5. **CLV:** for every graded leg, print the vig-free price when graded, the vig-free closing price (DraftKings via ESPN, plus a second book), "
                     "and the difference. Report the week's CLV count (positive / zero / negative) and average, and the record of positive-CLV vs negative-CLV legs. "
                     "A leg graded at market that closes **2+ points worse** gets a line in the autopsy saying whether the move had a cause on an opened page. "
                     "CLV is recorded only; it is not a probability adjustment.")


def apply(s):
    for a, b in ((PY_OLD, PY_NEW), (CLV_OLD, CLV_NEW)):
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, b)
    return s


sk = open('Master_Prompt_v1.6_SKILL.md', encoding='utf-8', newline='').read().replace('\r\n', '\n')
sk = apply(sk).replace('Master Prompt — v1.6', 'Master Prompt — v1.7', 1)
old_hdr = "v1.6 adopted Nov 24 2026 from the Week 12 audit (edits 1-2: Sections 7, 10). Sections 0-13 are Gemini's v1.2 text plus the v1.3, v1.4, v1.5 and v1.6 additions;"
assert old_hdr in sk, 'header anchor'
sk = sk.replace(old_hdr, "v1.6 adopted Nov 24 2026 from the Week 12 audit (edits 1-2: Sections 7, 10); v1.7 adopted Dec 2 2026 from the Week 13 audit "
                "(edits 1-2: Sections 7, 13C). Sections 0-13 are Gemini's v1.2 text plus the v1.3, v1.4, v1.5, v1.6 and v1.7 additions;")
open('Master_Prompt_v1.7_SKILL.md', 'w', encoding='utf-8', newline='').write(sk)

g = open('Master_Prompt_v1.6_for_Gemini.txt', encoding='utf-8', newline='').read().replace('\r\n', '\n')
g = apply(g).replace('MASTER PROMPT — v1.6', 'MASTER PROMPT — v1.7', 1)
open('Master_Prompt_v1.7_for_Gemini.txt', 'w', encoding='utf-8', newline='').write(g)

for dst in [os.path.join('..', '.claude', 'skills', 'cfb-parlay-model', 'SKILL.md'),
            os.path.join(os.path.expanduser('~'), '.claude', 'skills', 'cfb-parlay-model', 'SKILL.md')]:
    shutil.copyfile('Master_Prompt_v1.7_SKILL.md', dst)
print('ok')
