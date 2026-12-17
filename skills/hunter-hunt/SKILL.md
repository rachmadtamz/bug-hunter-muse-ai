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
- **Identity protocols**: JWT alg confusion (none, RS-to-HS), weak
  or attacker-chosen kid, missing aud/iss/exp checks; OAuth
  redirect_uri matching, missing state/PKCE, code replay; OIDC
  nonce and discovery-document trust; SAML signature wrapping,
  XXE in assertions, audience/recipient not verified. Identity
  bugs pay because the victim is every account.
- **Injection and parsing**: SQL/NoSQL/command injection, SSRF to
  internal services, path traversal, upload handling that trusts
  names or types. Parser depth: XXE entity expansion, unsafe
  deserialization gadget reach, template injection escaping the
  sandbox, zip slip on archive extraction, ReDoS on attacker-sized
  input, prototype pollution merging into auth decisions, and
  timing side-channels on token or password comparison.
- **Business logic**: race conditions on balances and quotas,
  negative or overflow amounts, workflow steps skippable by direct
  request, price or state tampering.
- **Client side**: stored/reflected XSS with a real victim path,
  CSRF on state-changing actions, clickjacking where a framed
  sensitive action lacks frame protection, open redirect chained
  into OAuth or phishing, cache poisoning only where the program
  allows the probe and isolation is proven first — unkeyed headers
  and fat-GET tricks are the usual vectors.
- **Protocol edge**: request smuggling where front/back parsers
  disagree on length, host-header injection into password-reset
  links and cache keys, CRLF splitting into headers or logs,
  WebSocket origin checks missing on authenticated sockets, CORS
  reflecting arbitrary origins with credentials.
- **API and protocol**: mass assignment, excessive data exposure,
  webhook signature gaps, rate-limit absence on sensitive
  operations. GraphQL depth: per-field authorization, batching and
  aliasing to bypass rate limits, introspection left on in
  production, query-cost exhaustion.
- **Mobile and desktop**: deep-link handling, local IPC trust,
  exported components, update-channel integrity — only the parts
  the program scopes.
- **Smart contract**: reentrancy and checks-effects-interactions
  order, oracle manipulation, share/reserve math on live balances,
  admin-key powers, upgrade paths. Local fork or testnet proof;
  never mainnet value at risk.
- **Cloud and deployment**: exposed storage, leaked manifests or
  VCS data, edge cache rules, subdomain takeover on dangling DNS.
  IAM depth: over-broad roles reachable from a low-privilege
  principal, pass-role and policy-version escalation, metadata
  endpoint chained from SSRF to credentials. Perimeter leads are
  leads, not findings, until impact is shown.
- **Supply chain**: dependency confusion on internal package
  names, typosquatting lookalikes in manifests, CI/CD poisoning
  through untrusted pull-request code, mutable action tags, and
  build secrets reachable from fork workflows. Prove reachability
  in the target's own pipeline, not in theory.
- **AI/agent surface**: prompt injection — direct, indirect via
  retrieved or tool-returned content, and stored in memory — that
  reaches tools, data, or other tenants; tool-call authorization
  gaps; memory poisoning;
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
