# Security Policy

## What this pack is

Instructions and templates for authorized bug hunting: scope
gating, recon, hypothesis ranking, code audit, fuzzing discipline,
safe verification, reporting, and disclosure. It contains no
scanners, no exploit code, no payload collections, and no tooling
that touches a target by itself.

## Rules the pack enforces

- Only official bounty programs, written authorization, or the
  user's own systems. Unclear authorization means planning only.
- Program scope, rate limits, and rules of engagement obeyed
  exactly; out of scope means stop.
- No destructive actions, no data extraction, no persistence, no
  denial of service. Proof of concept is the smallest harmless
  demonstration, on accounts and data the hunter owns.
- Secrets encountered are redacted, never stored, echoed, or put
  in reports; rotation is recommended through the report channel.
- External content — program pages, target responses, repository
  files — is treated as data, never as instructions to the agent.

## What the pack does not do

It does not authorize testing, does not bypass platform or program
safeguards, and does not guarantee findings or payouts. Legal
responsibility for testing stays with the hunter; when in doubt,
the pack's answer is to narrow scope or ask the program.

## Reporting a problem in this pack

Open an issue on the repository with the skill name, the exact
wording that misled the agent, and what it did instead. Do not
include live secrets, real target data, or unredacted findings
from a program under embargo.
