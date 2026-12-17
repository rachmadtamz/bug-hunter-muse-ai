# [Defect] in [component] allows [impact]

## Summary

[Attacker] can [action] against [victim/asset] because [root flaw].
Two or three sentences, no throat-clearing.

## Affected scope

- Asset: [exact program asset wording]
- Endpoint / file / contract: [exact]
- Version or commit: [exact]

## Classification

- CWE: [id and name]
- OWASP category (if the program uses it): [category]

## Severity

- CVSS vector: [vector] — [score]
- Justification per metric: [attack vector, complexity, privileges,
  interaction, scope, impacts — each tied to measured impact]
- Program severity table mapping: [level]

## Reproduction

1. [step from clean state, own test accounts]
2. [exact request]
3. Expected: [correct behavior]. Actual: [wrong outcome].

Minimal PoC and redacted evidence attached.

## Impact

Proven: [concrete harm, affected users, scale, preconditions].
Plausible extension (labelled, not proven): [if any].

## Suggested fix

[Smallest effective change at the root cause] plus regression test:
[test that would have caught it].

## Notes

- Found [date], verified [date], scope re-checked [date].
- Test accounts and tooling declared per program rules: [details].
- Duplicate search: [disclosed reports checked; how this differs].
