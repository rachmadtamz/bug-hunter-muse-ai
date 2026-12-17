---
name: hunter-disclose
description: Submission, triage follow-up, retest, and disclosure for hunt findings. Use after a report is ready or sent, or when the user says "submit temuan", "triage", "retest", "disclosure timeline", "follow up bounty", "retro hunt". Patience and records beat pressure.
---

# Hunter Disclose — Land It Cleanly

Submission is not the finish line. Triage questions, duplicate
judgments, fix verification, and the disclosure clock all decide
whether a good finding becomes a good outcome.

## Guard

Only authorized findings are submitted, through the program's
official channel only; never test a fix on
production beyond what the program invites for retest. Keep
details inside the embargo and disclosure rules from the scope
card. Redact secrets in every follow-up. No public hints, no
pressure tactics, no testing other researchers' findings.

## Submit

- Final scope re-check on submission day: asset still in scope,
  rules unchanged, finding still reproduces on the current
  version. A stale report wastes everyone's time.
- Submit once, completely, with the evidence pack attached.
  Note the report id, timestamp, and exact text sent
  (`templates/triage.md`).
- If the platform allows severity or asset fields, fill them to
  match the report body; mismatches slow triage.

## Triage follow-up

- Answer questions with evidence, not argument. If triage cannot
  reproduce, offer the cleanest possible step-by-step and check
  your own steps for a missing precondition first.
- Duplicate verdict: ask politely which report it duplicates if
  the platform allows, compare root causes, and accept the
  outcome if the match is real. Record the lesson for target
  selection — duplicates cluster where hunters cluster.
- Informative or out-of-scope verdict: read the reasoning, update
  the worthiness filter in the hunt ledger, and move on. Arguing
  a closed class rarely pays; hunting the next lead does.
- Severity dispute: restate measured impact with the CVSS
  justification once, clearly. Then let it go.

## Retest

When invited, verify the fix with the original PoC plus the
nearest variants: same boundary, sibling endpoints, the bypass
you would try next. Report pass or fail with evidence. A fix
that blocks the PoC but not the class is a new finding, reported
as such through the same channel.

## Disclosure and retro

- Follow the program's timeline: embargo, coordinated release,
  credit wording. Publish only what the rules allow, when they
  allow it, with secrets and personal data removed.
- Retro the hunt: which hypotheses paid, which classes were
  informative here, where coverage was thin, what the duplicate
  and triage outcomes teach about target choice. Feed it into
  the next scope card and ranking.
- Archive the hunt file: scope card, map, ledger, reports,
  verdicts. The archive is the asset that compounds.
