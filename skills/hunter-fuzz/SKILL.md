---
name: hunter-fuzz
description: Fuzzing and differential testing for bug hunting. Use when inputs are parsed or transformed, or when the user says "fuzzing", "fuzz target", "property-based", "differential testing", "parser fuzz", "crash hunting", "invariant test", "cari bug dengan fuzzing". For discovering unknown defects, not fixing a known bug — that is coding-debug. Local or authorized targets only, bounded runs, crashes minimized before reporting.
---

# Hunter Fuzz — Let Machines Find the Edge Cases

Fuzzing earns its place where input space is too large to reason
about by reading: parsers, decoders, protocol handlers, API
schemas, contract math. The goal is a minimized, reproducible
defect, not a pile of crashes.

## Guard

Fuzz only code and targets you are authorized to test — your own
builds, local checkouts, forks/testnets, or program assets whose
rules explicitly allow automated testing, inside scope and
their rate
limits. Never fuzz production shared infrastructure to exhaustion;
resource-exhaustion findings need the program's explicit blessing
and the gentlest possible proof. Secrets in corpora are redacted.

## Choose the technique by input shape

- **Coverage-guided fuzzing** for parsers and decoders: seed with
  valid samples, let coverage steer, keep the corpus small and
  interesting.
- **Property-based testing** where invariants are statable:
  round-trip identity, conservation of value, monotonicity,
  authorization never widens. The property is the oracle.
- **Differential testing** where a reference exists: two
  implementations, old vs new version, spec vs code. A mismatch
  is a lead; decide which side is wrong before calling it a bug.
- **API/schema fuzzing** against your own deployment or a scoped
  staging target: type confusion, boundary numbers, oversized or
  nested payloads, auth-state permutations.
- **Contract invariant fuzzing** on a local fork: handler-based
  sequences with ghost variables tracking what must always hold.
- **The ecosystem's own fuzzer first**: cargo-fuzz/libFuzzer for
  Rust parsers, Go's native `go test -fuzz` plus `-race` for
  concurrency, AFL++/libFuzzer with ASan/UBSan for C/C++,
  property libraries (proptest, Hypothesis, fast-check) where
  invariants are statable. The full map is `docs/tooling.md`.
  Verify the fuzzer and toolchain are installed before planning
  around them; never install without the user's permission, and
  an absent toolchain means static audit, stated plainly.

## Run discipline

- Bound every run: time, iterations, resources. A fuzz run
  without a budget is a denial-of-service against yourself.
- Sanitize and instrument where the stack allows; a crash without
  a stack or a violated invariant is a rumor.
- Deduplicate by root cause, not by crash signature alone.
- Minimize before believing: shrink the input until removing
  anything makes it pass. The minimal case usually names the
  defect and becomes the regression test or the PoC seed.
- Record corpus, seed, tool versions, and run bounds so the
  result reproduces on another machine.

## From crash to finding

A crash is a lead. `hunter-verify` decides whether it is
reachable by a real attacker, crosses a boundary, and matters to
the program or the codebase owner. Availability-only crashes on
local-only inputs are usually informative at best; memory-safety
or invariant breaks on remote input are the prize.
