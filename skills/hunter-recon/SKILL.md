---
name: hunter-recon
description: Attack-surface mapping for an authorized target. Use after the scope verdict, or when the user says "recon", "peta permukaan serangan", "attack surface", "entry point", "trust boundary", "fingerprint target", "prioritas target". Passive first; active probing only inside program rules and rate limits.
---

# Hunter Recon — Map Before Touching

Recon answers one question: where could an attacker the program
cares about actually reach something worth protecting? The output
is a ranked map, not a pile of tool output.

## Guard

Authorized target only, inside the scope card from `hunter-scope`.
Passive sources first; any active probing obeys the program's rate
limits and technique rules. No destructive checks, no data
extraction, secrets redacted on sight.

## Build the surface map

- **Entry points**: routes, API operations, uploads, webhooks,
  message consumers, CLI parsers, contract functions, mobile deep
  links — every place untrusted input crosses into the system.
- **Trust boundaries**: where identity is established, where
  authorization is decided, where tenant or account isolation is
  enforced, where privileged code consumes unprivileged data.
- **Assets behind each boundary**: accounts, money movement, stored
  files, admin functions, signing keys, other tenants' data. A
  boundary with nothing behind it is scenery.
- **Fingerprint, passively**: frameworks, versions, auth scheme,
  session shape, error style, headers, public docs and changelogs.
  Version numbers suggest known-vulnerability checks later; they
  prove nothing alone.
- **State families**: sessions, tokens, invites, password resets,
  API keys, cached decisions — anything issued, rotated, revoked,
  or expired. Lifecycle bugs live here.
- **Third parties**: payment, storage, identity, analytics, AI
  providers; note which are in scope and which are somebody else's
  program.
- **JS bundles and client code**: endpoints, feature flags, and
  internal hostnames shipped to the browser are map data; read
  bundles and source maps the target itself serves.
- **Git history**: public repos and leaked .git data reveal removed
  endpoints, old secrets to flag for rotation (redacted, never
  used), and where fixes were incomplete.
- **Dependency manifests**: lockfiles name exact versions; note
  parsers and auth libraries for the audit passes, and internal
  package names that must never resolve publicly.
- **Dangling DNS**: subdomains pointing at deprovisioned services
  are takeover candidates — record them, prove control only if
  the program explicitly allows it.
- **Languages and toolchain**: detect each language from
  manifests and extensions (`Cargo.toml`, `go.mod`,
  `package.json`, `composer.json`, `Gemfile`, `pom.xml`,
  `*.tf`, Dockerfiles) and record them on the map. The detected
  set decides which `hunter-hunt` language lenses load and
  which scanners/fuzzers in `docs/tooling.md` are even
  candidates. Note build-time code execution surface
  (`build.rs`, proc-macros, install scripts, CI definitions) —
  it is supply chain, not just build plumbing. A language you
  cannot identify gets flagged for official-documentation
  reading before hypotheses, not guessed idioms.

Record it in `templates/recon-map.md`, one row per entry point:
input, boundary crossed, asset behind it, auth required, notes.

## Rank targets

Score each row by reachability (unauthenticated beats admin-only),
asset value, boundary complexity (hand-rolled checks beat framework
defaults), and change rate (new code beats settled code). Hunt the
top of the list first; say explicitly what the bottom of the list
will not get covered and why.

## Recon discipline

- Public sources before packets: docs, repos, changelogs, job posts,
  certificate logs, prior disclosures for the same product.
- One account you own, then a second one: most authorization bugs
  need two principals to even observe. Never use another person's
  account or data as the second principal.
- Note what you did not map. An honest coverage gap beats a map
  that pretends to be complete.
- Stop recon when the map can rank hypotheses; recon that never
  ends is avoidance with better branding.
