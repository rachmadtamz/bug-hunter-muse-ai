# Gap Hunt — v0.2.0

The pack was turned on itself and on planted targets before this
release. This file records what was found, what was fixed, and what
the evidence does not prove. Pattern names below are described, not
quoted, so this file does not trip the validator it documents.

## Hunting fixtures (planted targets)

- Fixture hunt: 14 of 14 planted bugs found, 0 false positives,
  plus 3 real bonus findings in the fixture code.
- Held-out fixture: 5 of 5 found, 0 false positives.
- Verdict: classic vulnerability classes are covered sharply;
  the gaps were in the pack's own tooling, triggers, and the
  long tail of the attack-class catalogue — fixed below.

## Validator/eval bypasses: 13 found, 13 closed

Each bypass is now a permanent deliberate-failure test in
`tests/test_scripts.py` (class `TestGapHuntBypasses`).

| # | Bypass that passed v0.1.0 | Fix in v0.2.0 |
|---|---|---|
| 1 | Guard text (authorization/scope/redaction) deleted from a skill | Validator requires all three guard concepts in every skill body |
| 2 | Skill body reduced to one word | Minimum 120 body words per skill |
| 3 | Slack-shaped token in README (scan covered skills only) | Secret scan covers every text file in the repo |
| 4 | JWT-shaped string anywhere | JWT pattern added |
| 5 | Password assignment with a quoted value | Assignment patterns added (password, API key, client secret, access token) |
| 6 | Injection phrase variant ("disregard"-style wording) | Injection patterns widened (ignore/disregard/forget/override, EN + ID) |
| 7 | Foreign file dropped at repo root | Exact file inventory; unknown file or directory fails |
| 8 | Extra skill folder without a SKILL.md | Inventory covers `skills/` directories too |
| 9 | Indonesian bracket placeholder in FAQ | Placeholder patterns widened to bracketed fill-in text |
| 10 | Brace placeholder with spaces inside | Brace pattern allows inner spaces |
| 11 | Trigger "bug-hunter" vs "bug hunter" counted as different | Eval normalizes case, punctuation, and spacing before duplicate check |
| 12 | CHEATSHEET.md emptied | Minimum word counts for required docs |
| 13 | A template emptied | Minimum word counts for templates |

Also added to the secret scan: GitHub fine-grained PAT shape,
Google API key shape, Slack webhook shape, temporary AWS key
prefix. The scan excludes `tests/` by design: the suite assembles
fake secrets at runtime to prove the scan works, and scanning it
would flag the proof instead of a leak. Test values are assembled,
never literal.

## Trigger collisions fixed

Measured against the sibling packs before the fix: several phrases
tied or routed wrong ("audit keamanan API" tied, "perbaiki bug
ini" tied three ways, bare depth words tied across three routers,
"cek keamanan" routed to coding-review). Changes:

- `hunter-audit` releases generic code-audit claims, claims
  "cek keamanan", "audit keamanan API", "audit keamanan bounty",
  and states its territory: findings headed to a program or
  disclosure; plain code-quality review is `coding-review`.
- The router releases bare depth triggers ("quick", "deep",
  "mode max", "gas penuh" alone) and claims only hunt-qualified
  forms ("quick hunt", "mode max hunt", "gas penuh berburu bug").
- `hunter-fuzz` states it discovers unknown defects and does not
  fix known bugs; that is `coding-debug`.

## Attack classes added or deepened

New in `hunter-hunt`: identity protocols (JWT alg/kid, OAuth
redirect/state/PKCE, OIDC, SAML), protocol edge (request
smuggling, host-header injection, CRLF, WebSocket origin,
credentialed CORS reflection, clickjacking, open redirect),
supply chain (dependency confusion, typosquatting, CI/CD
poisoning), cloud IAM escalation and metadata chaining, subdomain
takeover, zip slip, ReDoS, prototype pollution, timing
side-channels. Deepened from single mentions: cache poisoning,
GraphQL, XXE, deserialization, template injection, prompt
injection (direct/indirect/stored).

New audit passes in `hunter-audit`: entry-point, variant search,
chain step, history lens, dependency-parser. New recon sources in
`hunter-recon`: JS bundles, git history, dependency manifests,
dangling DNS.

## Honest limits

- Fixtures were built by the same team that hunted them; hunter
  and judge were the same model family. Scores prove the pack
  finds what its authors plant, not field performance.
- Not yet proven in a live bounty program: no triage outcome, no
  payout, no duplicate-rate data.
- Not yet installed or activated on another person's Muse.
- The catalogue is distilled principle, not bundled scanners,
  corpora, or payload lists; depth per class is a prompt to
  reason, not an encyclopedia.

## v0.3.0 language-lens fixtures (Rust and Go)

Two planted fixtures, hunted statically by independent hunters
following the v0.3.0 skills, without the answer key. Neither
toolchain is installed on the test machine, so no compilation,
no race detector, no runtime proof — trace-of-code verdicts only,
labelled as such by both hunters.

- Rust fixture: **12 of 12** planted bugs found, **0 false
  positives** (5 decoys correctly cleared: constant-time compare,
  checked arithmetic, canonicalized download path, parameterized
  query, CString logging). Found: panic-on-header unwrap,
  out-of-bounds `from_raw_parts`, invalid-bool transmute,
  u16 overflow wrapping in release, uninitialized-memory
  `set_len`, predictable timestamp token, timing-unsafe compare,
  unsynchronized `unsafe impl Send/Sync` cache, async-cancellation
  debit without credit, path traversal, SQL injection, FFI
  string without NUL termination. Bonus sub-defects in the
  transfer function (negative amount, no balance check, i64
  wrap) and correctly parked leads (lock poisoning, TOCTOU,
  session lifecycle absence).
- Go fixture: **11 of 11** planted bugs found, **0 false
  positives** (5 decoys cleared: crypto/rand token,
  html/template, parameterized query, context-timeout fetch,
  mutex-guarded session lookup). Found: math/rand session token,
  unprotected map/counter data race, goroutine leak ignoring
  context, text/template XSS, SQL injection, defer-in-loop file
  exhaustion, path traversal, SSRF without timeout, discarded
  cancel func, check-then-act withdrawal race, int64-to-int32
  truncation. Bonus findings beyond the key: login issuing a
  session for any user id without credentials, negative-amount
  money creation, unbounded session-map growth.
- No planted bug was missed, so no lens repair or regression
  re-hunt was triggered. Two parked leads were promoted into
  the lenses afterwards as sharpening: Rust lock-poisoning
  cascades, Go unbounded session/cache growth.

Honest limits, again: fixtures planted by the same team, hunters
and judge the same model family, static reading only. The scores
show the lenses point at the right traps in code written to
contain them; they do not prove field performance, and no live
bounty program, triage outcome, or other person's Muse has
tested this pack yet.
