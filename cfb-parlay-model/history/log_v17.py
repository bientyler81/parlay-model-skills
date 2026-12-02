"""Record v1.7 adoption (Week 13 audit edits 1-2, approved by the user Dec 2 2026). Run from 01_Master_Prompt/."""
import os


def edit(p, pairs):
    raw = open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in raw; s = raw.replace('\r\n', '\n')
    for a, b in pairs:
        assert a in s, (p, a[:60]); s = s.replace(a, b, 1)
    if crlf: s = s.replace('\n', '\r\n')
    open(p, 'w', encoding='utf-8', newline='').write(s)


row = ("| v1.7 | Dec 2 2026 | Claude, from the Week 13 audit (approved by the user) | 1) Section 7: a Pythagorean flag is context only (Tier 3), even when CFBD's EPA margin agrees; "
       "it never moves a probability or grade (removes the v1.6 EPA-agreement exception). Evidence: Week 13 flags (all EPA-agreed) 3-6 ATS; flag-based adjustments 1-4; Weeks 11-13 flags 8-13. "
       "2) Section 13C item 5: record CLV (graded vs closing vig-free price) for every graded leg; explain any leg that closes 2+ points worse. Evidence: Week 13 positive-CLV legs 8-1, others 1-3; Alabama -4.4 CLV, lost. |\n")
p = 'Master_Prompt_History.md'
s = open(p, encoding='utf-8').read()
i = s.index('| v1.6 |'); j = s.index('\n', i) + 1
s = s[:j] + row + s[j:]
a = 'Files (current): `Master_Prompt_v1.6_SKILL.md` and `Master_Prompt_v1.6_for_Gemini.txt` (built by `build_v16.py`). Earlier: `Master_Prompt_v1.5_SKILL.md`'
assert a in s
s = s.replace(a, 'Files (current): `Master_Prompt_v1.7_SKILL.md` and `Master_Prompt_v1.7_for_Gemini.txt` (built by `build_v17.py`). Earlier: `Master_Prompt_v1.6_SKILL.md`, `Master_Prompt_v1.5_SKILL.md`')
open(p, 'w', encoding='utf-8').write(s)

edit(os.path.join('..', 'CLAUDE.md'), [('master prompt v1.6', 'master prompt v1.7'),
                                       ('`01_Master_Prompt/Master_Prompt_v1.6_SKILL.md`', '`01_Master_Prompt/Master_Prompt_v1.7_SKILL.md`'),
                                       ('## Non-negotiable rules (v1.6)', '## Non-negotiable rules (v1.7)')])
edit(os.path.join('..', '00_PROJECT_CONTEXT.md'),
     [('- The method is **master prompt v1.6**', '- The method is **master prompt v1.7**'),
      ('adopted Nov 24 2026. See `01_Master_Prompt/Master_Prompt_History.md`.',
       'adopted Nov 24 2026. v1.7 (Week 13 audit: Pythag flag is context only even with EPA agreement; record CLV for every graded leg in the audit) adopted Dec 2 2026. See `01_Master_Prompt/Master_Prompt_History.md`.'),
      ('  1. Paste `01_Master_Prompt/Master_Prompt_v1.6_for_Gemini.txt` into the Gemini chat so Gemini runs v1.6 too.',
       '  1. Paste `01_Master_Prompt/Master_Prompt_v1.7_for_Gemini.txt` into the Gemini chat so Gemini runs v1.7 too.'),
      ("**Awaiting the user's Approve/Reject/Modify; READY FOR WEEK 14 (conference title week) after that.**",
       "**Both APPROVED by the user Dec 2 2026: live as master prompt v1.7 (both skill copies identical; Gemini copy saved). READY FOR WEEK 14 (conference title week).**")])
edit(os.path.join('Proposed', 'v1.7_proposed_from_Week13_audit.md'),
     [('Status: AWAITING THE USER (Approve / Reject / Modify each edit).', 'Status: APPROVED by the user Dec 2 2026 (edits 1-2). Live in v1.7. Watch items stay watch items.')])
edit(os.path.join('..', '08_Weekly_Reviews', 'Week13_Audit.md'),
     [('## 5. PROPOSED EDITS (awaiting the user: Approve / Reject / Modify)', '## 5. PROPOSED EDITS (edits 1-2 APPROVED Dec 2 2026, live in v1.7)'),
      ('Week 13 is audited and CT12 is settled (-$10). Edits 1-2 are waiting for the user. **READY FOR WEEK 14 SLATE once edits 1-2 are approved, rejected or modified.**',
       'Week 13 is audited, CT12 is settled (-$10), and edits 1-2 are approved (v1.7). **READY FOR WEEK 14 SLATE.**')])
open(os.path.join('..', '06_Chat_Archive', 'Session6_Week13_Rundown_Ticket_Audit.md'), 'a', encoding='utf-8').write(
    '- the user approved both edits (Dec 2). Master prompt v1.7 built by `01_Master_Prompt/build_v17.py`; both skill copies updated and identical; Gemini copy `Master_Prompt_v1.7_for_Gemini.txt` saved; logged by `log_v17.py`. READY FOR WEEK 14 SLATE.\n')
print('ok')
