---
name: hunter-hunt
description: Attack-hypothesis generation and worthiness filtering for bug bounty. Use when choosing what to test on a mapped surface, or when the user says "hipotesis serangan", "attack hypothesis", "kelas serangan", "OWASP", "bounty-worthy", "informative", "IDOR", "SSRF", "injection hunt". Kills local-only and informative leads early.
---

# Hunter Hunt — Hypotheses Worth Money

Hunting is hypothesis management. Each lead is a claim — attacker,
input, boundary, victim, asset — that testing either confirms or
kills. Leads without all five parts are not yet hypotheses.

## Guard

Authorized target, scope card obeyed, rate limits respected. No
destructive payloads, no data extraction, proof kept minimal,
secrets redacted. A hypothesis that needs a forbidden technique is
parked, not pursued quietly.

## Generate hypotheses from the map

Walk the recon map boundary by boundary and ask, per entry point:
what does the attacker control, what does the code assume, and what
breaks if the assumption is false? Draw classes from the standard
catalogues, then translate each into this target's concrete shape:

- **Access control**: object-level checks missing or inconsistent
  (IDOR/BOLA), function-level gaps, tenant isolation leaks,
  privilege transitions that skip a step.
- **Authentication and session**: token lifecycle, reset and invite
  flows, session fixation or non-revocation, MFA bypass paths,
  credential stuffing surface the program actually rewards.
- **Injection and parsing**: SQL/NoSQL/command/template injection,
  SSRF to internal services, XXE, deserialization, path traversal,
  upload handling that trusts names or types.
- **Business logic**: race conditions on balances and quotas,
  negative or overflow amounts, workflow steps skippable by direct
  request, price or state tampering.
- **Client side**: stored/reflected XSS with a real victim path,
  CSRF on state-changing actions, cache poisoning only where the
  program allows the probe and isolation is proven first.
- **API and protocol**: mass assignment, excessive data exposure,
  GraphQL/RPC authorization per field, webhook signature gaps,
  rate-limit absence on sensitive operations.
- **Mobile and desktop**: deep-link handling, local IPC trust,
  exported components, update-channel integrity — only the parts
  the program scopes.
- **Smart contract**: reentrancy and checks-effects-interactions
  order, oracle manipulation, share/reserve math on live balances,
  admin-key powers, upgrade paths. Local fork or testnet proof;
  never mainnet value at risk.
- **Cloud and deployment**: exposed storage, metadata endpoints,
  leaked manifests or VCS data, edge cache rules — perimeter leads
  are leads, not findings, until impact is shown.
- **AI/agent surface**: prompt injection that reaches tools, data,
  or other tenants; tool-call authorization gaps; memory poisoning;
  agents holding wallet or transaction authority without spend
  limits, pre-send simulation, or circuit breakers. The model is
  untrusted input handling, not magic.
- **Framework lenses** (apply the target's own): Django/Laravel/
  Rails mass assignment and CSRF gaps, ORM raw-query escapes,
  debug/deployment settings shipped to production; Spring/Quarkus
  authn/authz annotation gaps, JWT/OIDC validation, CORS and
  header policy; Perl taint-mode and shell-execution paths. The
  framework's defaults are controls; every place the app opts out
  of them is a hypothesis.
- **Configuration surface**: agent and CI configuration as attack
  surface — instructions, hooks, MCP/tool definitions, and
  settings that an attacker-controlled file could poison.

## The worthiness filter

Rank surviving hypotheses by expected value: severity the program
pays × probability × reachability, divided by testing cost. Kill
early, in writing, the classes programs routinely close as
informative: self-XSS, missing headers without impact, version
banners, theoretical issues needing an already-compromised victim,
and anything requiring physical access or a rooted device unless
the program says otherwise.

## Ledger discipline

Every hypothesis gets a status: open, testing, killed (with the
evidence that killed it), or confirmed (handed to `hunter-verify`).
Killed leads stay in the ledger so the next session does not
re-hunt them. Coverage is the ledger, not a feeling.
