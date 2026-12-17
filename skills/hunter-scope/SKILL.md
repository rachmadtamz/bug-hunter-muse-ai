---
name: hunter-scope
description: Authorization and program-rules gate before any bug hunt. Use when starting on a program or target, or when the user says "cek scope", "scope program", "aturan bounty", "safe harbor", "in scope", "out of scope", "severity table", "duplicate policy", "rules of engagement". Hard gate — unclear authorization or scope stops the hunt at planning.
---

# Hunter Scope — The Gate

No scope verdict, no hunt. This skill converts a program page (or a
client's written authorization) into a fence the rest of the pack
works inside, and it is the only skill allowed to widen that fence —
by re-reading the rules, never by optimism.

## Guard

Only authorized targets and official programs. Respect scope, rate
limits, and program rules exactly as written. Nothing destructive,
no data extraction, minimal proof only, secrets redacted. Anything
outside the fence is a stop, reported to the user, not tested.

## Build the scope card

From the program's own text, record verbatim where it matters:

- **Assets**: exact domains, apps, repos, contracts, versions in
  scope; exact exclusions. Wildcards read literally — a subdomain
  the wildcard does not cover is out.
- **Authorization basis**: public program, invitation, or written
  permission, with the date checked. Rules change; re-check before
  submitting, not just before hunting.
- **Safe harbor**: what the program promises researchers who follow
  the rules, and what voids it.
- **Allowed techniques**: scanning, fuzzing, social engineering,
  physical, automated tooling, test accounts — each is allowed,
  forbidden, or silent. Silence is not permission for noisy or
  invasive techniques; ask or stay passive.
- **Rate and load limits**: request rates, concurrency, forbidden
  hours, production vs staging. Default to the gentlest rate that
  still answers the question.
- **Severity table**: what the program pays per severity and class,
  and which classes are explicitly informative or out of scope.
  This table prices the hunt before it starts.
- **Duplicate policy**: first-valid wins, how duplicates are judged,
  whether partial credit exists. It decides how fast a confirmed
  finding must be reported.
- **Disclosure rules**: embargo period, public disclosure allowed or
  not, coordinated timeline, credit policy.

Use `templates/scope.md`; an empty field is an open question, not a
detail to improvise later.

## Stop conditions (write them before starting)

Stop and report to the user when: the target turns out to be a third
party's asset; testing would touch real user data beyond the minimum
proof; a technique the next step needs is forbidden or unaddressed;
the program pauses or the scope shrinks mid-hunt; or a finding's
impact is already proven and further probing only adds risk.

## Verdicts

End with one of three, in writing: **in scope** (assets and
techniques named), **planning only** (authorization or rules
unclear — public-source reading and hypothesis work may proceed,
active testing may not), or **out of scope** (do not test; if the
user owns the asset, route to the coding pack as a normal audit).

Ambiguity resolves toward the narrower reading. A bounty earned
outside the rules is usually no bounty at all, and the legal risk
sits with the hunter.
