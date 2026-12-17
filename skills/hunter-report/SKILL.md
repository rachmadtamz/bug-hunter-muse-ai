---
name: hunter-report
description: Submission-ready vulnerability reporting. Use when a finding is confirmed and must be written up, or when the user says "tulis laporan bounty", "report temuan", "CVSS", "CWE", "severity scoring", "anti duplicate", "laporan siap submit". One finding per report, impact first, reproduction exact.
---

# Hunter Report — Write It So Triage Says Yes

Triagers reward clarity and punish homework. A report's job is to
make the finding undeniable in one read: what breaks, who is
hurt, how to reproduce, why it matters, how to fix.

## Guard

Report only findings from authorized testing, through the
program's official channel only. Redact
secrets, tokens, and personal data from every screenshot, request,
and log. Do not publish details outside the disclosure rules the
scope card recorded. One finding per report unless the program
asks otherwise.

## Structure (use templates/report.md)

- **Title**: defect + component + impact in one line. A triager
  should grasp severity from the title alone.
- **Summary**: two or three sentences — attacker, flaw, victim,
  asset. No throat-clearing.
- **Affected scope**: exact asset, endpoint, version, or commit,
  matching the program's asset list wording.
- **Classification**: CWE for the root weakness; OWASP category
  where the program uses it.
- **Severity**: CVSS vector with each metric justified by the
  measured impact, mapped to the program's own severity table.
  Score the bug you proved, not the bug you imagine.
- **Reproduction**: numbered steps from clean state, exact
  requests, expected vs actual behavior. Attach the minimal PoC
  and the evidence pack from `hunter-verify`.
- **Impact**: concrete harm, affected users, scale, preconditions.
  Separate proven impact from plausible extension, and label each.
- **Suggested fix**: smallest effective change at the root cause,
  plus the regression test that would have caught it. Owners fix
  faster when the fix is obvious.
- **Timeline and notes**: when found, when verified, anything the
  program's rules asked you to declare (test accounts, tooling,
  rate used).

## Anti-duplicate, anti-informative

Before submitting, search the program's disclosed reports, the
repo's issues and advisories, and recent CVEs for the same root
cause. If a near-duplicate exists, say how yours differs — new
asset, new boundary, worse impact — or do not submit. Re-read
the informative list one last time; if the finding is on it,
the honest move is to keep hunting.

## Tone

Factual, brief, no threats, no deadline pressure beyond the
program's own disclosure policy. You are handing an owner a
defect in their house; write like a professional they would
invite back.
