---
name: hunter-verify
description: Safe reproduction and false-positive killing for hunt findings. Use before believing or reporting any candidate, or when the user says "verifikasi temuan", "reproduksi aman", "PoC minimal", "proof of concept", "false positive", "second check", "bukti dampak". No finding is confirmed without a reproduction and an independent check.
---

# Hunter Verify — Earn the Right to Report

A candidate is a claim. Verification is where claims go to die —
cheaply, before they cost reputation with a triager or a
maintainer. What survives is a finding with evidence.

## Guard

Reproduce only inside authorization and scope, with the smallest
harmless proof: your own accounts, your own data, local builds,
forks, or staging. Stop the moment impact is proven; never
escalate a proof into real harm, real data, or other users'
accounts. Secrets are redacted in every artifact.

## The verification loop

1. **State the claim precisely**: attacker, precondition, input,
   boundary crossed, victim, asset, observed wrong outcome. A
   claim that cannot be stated cannot be verified.
2. **Reproduce from clean state**: fresh account, fresh build, or
   reset target. Note exact versions and configuration; a bug
   that needs yesterday's state is a different bug.
3. **Minimise**: remove steps and shrink inputs until the proof
   is the smallest sequence that still demonstrates impact.
   Minimal proofs survive triage; sprawling ones invite doubt.
4. **Attack your own claim**: hunt the innocent explanation —
   intended behavior, documented exception, your own test data,
   a control you bypassed only because you hold privileges the
   attacker would not. Check the program's known-issues and
   informative list again.
5. **Measure impact honestly**: what exactly can the attacker
   read, change, or deny, for whom, at what scale, with what
   preconditions? Severity follows the measured impact, not the
   scariest sentence you can write.
6. **Second check, independent**: a fresh reviewer (or a fresh
   session with only the claim and the proof) tries to refute it.
   Findings that need the author's narration to look real are
   not ready.

## Verdicts

- **Confirmed**: reproduced, minimised, impact measured, second
  check survived. Hand to `hunter-report` with the evidence pack.
- **Primitive**: a real weakness that needs another defect to
  matter. Record it, chain it if a partner defect appears, do
  not report it as standalone impact.
- **Killed**: false positive or intended behavior, with the
  evidence that killed it written into the ledger.
- **Blocked**: cannot verify inside the rules (needs a forbidden
  technique or production data). Report the blocker to the user;
  never verify by breaking the fence.

## Evidence pack

Versions, configuration, exact steps, requests and responses
(redacted), timestamps, and the before/after state. Someone else
must be able to reproduce from the pack alone.
