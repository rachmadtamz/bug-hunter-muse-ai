---
name: hunter-hunt
description: Attack-hypothesis generation and worthiness filtering for bug bounty. Use when choosing what to test on a mapped surface, or when the user says "hipotesis serangan", "attack hypothesis", "kelas serangan", "OWASP", "bounty-worthy", "informative", "IDOR", "SSRF", "injection hunt", "lensa bahasa", "language lens". Kills local-only and informative leads early.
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

## Language lenses

The workflow is language-agnostic; the traps are not. Recon
detects the language from manifests and extensions, then this
lens loads. Signals are grep seeds, not verdicts — trace input
to the sink before believing any of them. Unknown language:
general principles plus the language's official documentation
first, never guessed idioms.

- **Rust** — signals: `unsafe`, `unwrap`/`expect`, `transmute`,
  `from_raw_parts`, `set_len`, `as` casts, `extern "C"`,
  `unsafe impl Send/Sync`, `build.rs`. Traps: unsafe blocks whose
  invariants caller input can break (length, aliasing, lifetime);
  FFI boundaries (missing NUL termination, panic unwinding across
  `extern "C"`, ownership double-free); `unwrap`/`expect`/indexing
  on attacker-shaped input as a panic denial-of-service;
  arithmetic that panics in debug but wraps in release, and
  `as`-cast truncation of lengths and amounts; manual `Send`/
  `Sync` making shared mutable state race; async cancellation
  between debit and credit, locks held across `.await`;
  `build.rs` and proc-macros executing at build time, so their
  dependencies are supply chain with code execution;
  `lock().unwrap()` poisoning cascades, where one panic while
  holding a lock fails every later user of it.
- **Go** — signals: `math/rand`, `text/template`, `fmt.Sprintf`
  near SQL, `defer` in loops, discarded cancel funcs, bare
  goroutines writing shared maps. Traps: data races on maps and
  counters (concurrent map write crashes the process);
  goroutine leaks on unbuffered channels and unstopped tickers;
  `math/rand` tokens and session ids; `text/template` where
  `html/template` belongs; SQL built by string formatting;
  `defer` inside loops exhausting files/connections; missing
  `context` cancellation and timeouts on outbound calls;
  int64-to-int32 and signed-to-unsigned conversion of amounts
  and lengths; ignored `err` on authentication checks; session
  or cache maps that grow without expiry, an unauthenticated
  memory-exhaustion path.
- **C/C++** — signals: `strcpy`, `sprintf`, `memcpy`, `malloc`,
  `free`, casts, `sizeof` on pointers. Traps: buffer overflow
  from length arithmetic, use-after-free and double free,
  format-string with attacker format, signed-overflow undefined
  behavior the optimizer exploits, uninitialized memory returned
  across a boundary.
- **JVM (Java/Kotlin/Scala)** — signals: `ObjectInputStream`,
  `XMLDecoder`, SpEL/EL evaluation, reflection on class names,
  `DocumentBuilderFactory` without feature hardening. Traps:
  native deserialization gadget reach, XXE, expression-language
  injection, class-loading from attacker names, annotation gaps
  where a sibling endpoint carries the auth annotation.
- **JS/TS** — signals: `eval`, `Function(`, `__proto__`,
  `merge`/`extend` on request bodies, regex on unbounded input.
  Traps: prototype pollution reaching auth decisions, eval of
  data, ReDoS, npm supply chain (install scripts, typosquats,
  compromised maintainers), JWT verified with attacker-chosen
  algorithm.
- **Python** — signals: `pickle`, `yaml.load` without SafeLoader,
  `eval`/`exec`, `subprocess` with `shell=True`, Jinja string
  templates from input. Traps: deserialization code execution,
  SSTI escaping the sandbox, command injection through shell
  strings, Django/Flask debug and mass-assignment settings in
  production.
- **PHP** — signals: `==` on tokens/hashes, `unserialize`,
  `include` with request data, `md5`/`sha1` for passwords.
  Traps: type juggling in loose comparison auth (`0 == "token"`),
  object injection, local file inclusion, Laravel mass
  assignment and raw-query escapes.
- **Ruby/Rails** — signals: `permit!`, `YAML.load`, `ERB.new`
  on input, `constantize` on params. Traps: mass assignment
  past strong parameters, YAML deserialization, template
  injection, class instantiation from attacker names.
- **Swift/Kotlin mobile** — signals: deep-link handlers,
  WebView JavaScript bridges, `UserDefaults`/SharedPreferences
  for tokens. Traps: deep links reaching privileged actions
  without auth, bridge methods exposed to any loaded page,
  secrets outside keychain/keystore, exported components
  trusting caller identity.
- **Solidity** — signals: external calls before state updates,
  `tx.origin`, `delegatecall`, spot-price oracle reads,
  `selfdestruct`, initializer functions. Traps: reentrancy,
  oracle manipulation, missing access control on admin and
  upgrade paths, proxy initialization takeover, share-math
  rounding against depositors.
- **Move/Solana** — signals: account arguments without owner or
  signer checks, `invoke` with attacker-chosen program id,
  unchecked arithmetic in release profiles. Traps: missing
  signer/owner validation, account substitution, PDA seed
  confusion, arithmetic that wraps where the language profile
  allows it.
- **SQL, shell, config, IaC** — signals: string-built queries
  and commands anywhere, Terraform/Kubernetes/Dockerfile
  privilege (`privileged: true`, host network, root user),
  public buckets and security groups, secrets in manifests.
  Traps: injection through the one unparameterized query,
  container escape surface, public exposure of internal
  services, credentials committed beside the code that uses
  them.

Tooling per ecosystem — scanners, fuzzers, dependency audits,
and the verify-before-claiming rules — lives in
`docs/tooling.md`. A tool hit is a lead for `hunter-verify`,
never a finding by itself.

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
