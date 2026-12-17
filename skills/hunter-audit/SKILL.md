---
name: hunter-audit
description: Source-code security audit for bug hunting, for findings headed to a bounty program or disclosure. Use when reading code to find exploitable defects, or when the user says "audit kode keamanan", "cek keamanan", "audit keamanan API", "audit keamanan bounty", "unit review", "cross-unit", "lifecycle audit", "dependency reachability", "diff review keamanan". Plain code-quality review is coding-review territory, not this skill. Read-only by default; findings need a concrete affected principal and asset.
---

# Hunter Audit — Reading Code Like an Attacker

Audit finds defects whose cause is visible in source before any
packet is sent. It works the same on the user's own code, a
competition codebase, an open-source repo under a program, or an
authorized research target — the scope card decides which.

## Guard

Authorized code and targets only; program rules and rate limits
bind any live follow-up. Audit is read-only unless the user asks
for fixes (then the coding pack owns the patch). No data
extraction, minimal proof, secrets redacted and never copied into
notes.

## Passes, each hunting a different defect shape

- **Unit pass**: one module or a handful of related files at a
  time, read fully. Finds defects whose cause and missing control
  live together: unchecked input, wrong comparison, missing
  authorization on one handler among many.
- **Cross-unit pass**: follow the open questions units raised —
  a check in one place, its bypass in another; a value validated
  here, trusted there. Most serious findings need two units.
- **Lifecycle pass**: one state family end to end — sessions,
  tokens, invites, resets, grants, cached decisions. Hunt states
  that ended, expired, or changed owner yet are still accepted,
  and races between check and use.
- **Dependency pass**: for each locked dependency with a known
  advisory, one reachability verdict: does this code actually
  reach the vulnerable path with attacker-controlled input?
  Unreachable advisories are notes, not findings.
- **Diff pass**: review one change for defects it introduces,
  including weakened checks and new entry points, against the
  pre-change behavior.
- **Entry-point pass**: enumerate every way untrusted input
  enters (routes, parsers, consumers, file formats, IPC) and check
  each one's first control; an entry point nobody listed is where
  audits go blind.
- **Variant search**: once one defect shape is confirmed, grep the
  whole codebase for its siblings — same sink, same missing check,
  same copied helper. One finding is a sample, not the population.
- **Chain step**: ask what each confirmed defect unlocks next —
  info leak into auth bypass, low-privilege write into stored XSS,
  SSRF into metadata credentials. Severity lives in the chain.
- **History lens**: read recent commits, reverted fixes, and
  prior advisories around the target area; regressions and
  incomplete fixes are the cheapest serious findings.
- **Dependency-parser pass**: where a dependency parses attacker
  input (archive, image, XML, template, deserializer), audit the
  call site's options and limits, not just the advisory list.
- **Whole-repo pass**: map first (entry points, data flows, auth
  decisions), then read deep where a mistake costs most. Report
  what was not read.
- **Language-lens pass**: run the detected language's lens from
  `hunter-hunt` as an audit checklist — grep its signals
  (`unsafe`/`unwrap`/`transmute` in Rust, `math/rand`/
  `text/template`/discarded cancels in Go, deserialization and
  eval sinks elsewhere), then trace each hit's input path.
  Signals without attacker reach are notes. Scanner output
  (`docs/tooling.md`) enters here as leads for the same tracing,
  after verifying the tool is actually installed; never install
  one without the user's permission.

## Reading discipline

- Trace attacker-controlled data from entry to sink; mark every
  validation, encoding, and authorization decision on the path.
  A control that exists but is not on the path does not exist.
- Compare sibling handlers: the one that differs is the finding
  candidate. Framework defaults are controls; hand-rolled
  replacements are suspects.
- For contracts: entrypoints, value flow, external calls and
  their ordering, oracle sources, admin powers, upgrade surface.
- For agent/AI code: where untrusted content becomes tool calls,
  file writes, or memory; authorization at the action boundary,
  not only at the prompt.
- Every candidate names principal, asset, and boundary crossed,
  or it is parked as a lead. Candidates go to `hunter-verify`;
  audit alone never declares a confirmed finding.

## Coverage ledger

Record units read, passes run, leads parked with reasons, and
areas deliberately skipped. In max mode, a second independent
pass re-reads the units the first pass left most open.
