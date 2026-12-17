# Source Coverage

Per-item audit of the installed skills this pack distils. Status:
**ADA** = principle present in this pack, rewritten original;
**SEBAGIAN** = essence present, source depth not fully carried;
**TIDAK DIAMBIL** = deliberately excluded, with reason. No source
text is copied verbatim anywhere in this pack.

## ECC — security-bounty-hunter (affaan-m/ECC, MIT)

| Item | Status | Where |
|---|---|---|
| Remotely-reachable, reportable focus | ADA | Router worthiness filter, `hunter-hunt` |
| Throw away informative/local-only patterns | ADA | Worthiness filter, anti-informative in `hunter-report` |
| Platform triage question "does this pay" | ADA | Severity table pricing in `hunter-scope` |
| Repository scanning workflow | SEBAGIAN | Generalized to any scoped target, not repo-only |

## ECC — security-review, web-perimeter-owasp-2025-audit, defi-amm-security, agent-security-hardening (MIT)

| Item | Status | Where |
|---|---|---|
| Auth/input/secrets/endpoint checklist | ADA | `hunter-hunt` classes, `hunter-audit` passes |
| Passive perimeter leads, unverified areas named | ADA | Cloud/perimeter class with lead-vs-finding rule |
| Cache-poisoning probe isolation discipline | SEBAGIAN | Kept as rule: program must allow, isolation proven first; probe recipes not carried |
| AMM reentrancy/oracle/share-math checks | ADA | Smart-contract class, fork-only proof |
| Agent trust-boundary hardening | ADA | AI/agent class, action-boundary authorization |
| Framework-specific hardening snippets | TIDAK DIAMBIL | Coding pack territory; this pack hunts, it does not patch |

## Cloudflare security-audit-skill (MIT)

| Item | Status | Where |
|---|---|---|
| Trust-boundary finding definition | ADA | Router filter, audit candidate rule |
| Unit review / second pass | ADA | `hunter-audit` unit pass, max-mode second pass |
| Cross-unit pass | ADA | `hunter-audit` cross-unit pass |
| Lifecycle pass (state families) | ADA | `hunter-audit` lifecycle pass, recon state families |
| Dependency reachability verdicts | ADA | `hunter-audit` dependency pass |
| Diff review workflow | ADA | `hunter-audit` diff pass |
| Second check / false-positive kill | ADA | `hunter-verify` independent check |
| Recon and attack-class catalogues | SEBAGIAN | Classes distilled into `hunter-hunt`; the source's large per-class files and agent orchestration scripts not carried |
| Entry-point, variant-search, chain, history, dependency-parser passes | ADA | Added v0.2.0 gap hunt: five passes in `hunter-audit`, recon sources (JS bundles, git history, manifests, dangling DNS) in `hunter-recon` |
| Coverage ledger | ADA | Hunt ledger in router, audit coverage ledger |
| Bundled Node tooling and report schema | TIDAK DIAMBIL | Pack stays instruction-only; templates replace schema |

## addyosmani/agent-skills — security-and-hardening (MIT)

| Item | Status | Where |
|---|---|---|
| Threat-model-first | ADA | Recon boundaries before hypotheses |
| External input hostile, authz mandatory | ADA | Hunt classes, audit data tracing |
| Dependency/supply-chain triage | SEBAGIAN | Reachability verdicts; audit-tool recipes not carried |
| Hardening implementation guidance | TIDAK DIAMBIL | Fix belongs to coding pack |

## obra/superpowers — systematic-debugging (MIT)

| Item | Status | Where |
|---|---|---|
| Reproduce before fixing | ADA | `hunter-verify` loop, clean-state reproduction |
| Root cause with evidence | ADA | Claim statement, innocent-explanation attack |
| Hypothesis ranking, cheapest discriminator | SEBAGIAN | Expected-value ranking in `hunter-hunt` |
| General bug-fixing workflow | TIDAK DIAMBIL | `coding-debug` owns it |

## DietrichGebert/ponytail — ponytail-audit (MIT)

| Item | Status | Where |
|---|---|---|
| Map first, trace main flows | ADA | `hunter-recon`, whole-repo pass |
| Ranked findings, plain language | ADA | Report structure, recon ranking |
| Read-only, changes nothing | ADA | Audit default; fixes routed to coding pack |
| Bloat/deletion audit | TIDAK DIAMBIL | Quality audit, not bug hunting |

## morluto/rea — reverse-engineer-anything (MIT)

| Item | Status | Where |
|---|---|---|
| Bounded inspection, evidence from shipped artifact | SEBAGIAN | Principle only: claims need runtime evidence when source is absent; stated in audit/verify discipline |
| REA tooling, MCP registration, decompilation workflow | TIDAK DIAMBIL | Separate installed skill; pack must not depend on it |

## User's own packs — coding-debug, coding-review

| Item | Status | Where |
|---|---|---|
| Adversarial panel lenses | ADA | Hunt classes, audit passes |
| Fuzz/property/mutation layering | ADA | `hunter-fuzz` technique choice |
| Precedence: finding vs fix | ADA | Router precedence section |

## ECC framework and niche security skills (MIT) — lenses, not workflow

Inventoried from the installed set; distilled as target-specific
lenses inside `hunter-hunt` / `hunter-audit`, not as separate
skills, so triggers stay one-owner-per-phase.

| Installed skill | Status | Where / reason |
|---|---|---|
| django-security, laravel-security, rails-security | SEBAGIAN | Mass-assignment, CSRF, ORM-escape, deployment-settings lenses in `hunter-hunt`; framework fix recipes not carried (coding territory) |
| springboot-security, quarkus-security | SEBAGIAN | Authn/authz annotation, JWT/OIDC, CORS/header lenses; Java implementation patterns not carried |
| perl-security | SEBAGIAN | Taint-mode and shell-execution lens; perlcritic policy detail not carried |
| llm-trading-agent-security | SEBAGIAN | Wallet-authority, spend-limit, simulation, circuit-breaker checks in AI/agent class; MEV/trading specifics not carried |
| security-scan (AgentShield config audit) | SEBAGIAN | Agent/CI configuration as attack surface; the scanner tool itself not bundled |
| agent-architecture-audit, production-audit, workspace-surface-audit, automation-audit-ops, click-path-audit, performance-audit, rea-ci-tests-audit, ecc-tools-cost-audit | TIDAK DIAMBIL | Quality/ops/cost audits, not vulnerability hunting; ponytail-audit already covers map-first audit |
| a11y-debugging, cookie-debugging, memory-leak-debugging, debug-optimize-lcp, agent-introspection-debugging, debugging-and-error-recovery | TIDAK DIAMBIL | General debugging; `coding-debug` owns it, hunter-verify takes the reproduction discipline only |

## v0.2.0 gap-hunt additions (principle sources)

| Item | Status | Where |
|---|---|---|
| Identity-protocol classes (JWT/OAuth/OIDC/SAML) | ADA | `hunter-hunt`; principle from ECC framework lenses + OWASP perimeter catalogue |
| Protocol-edge classes (smuggling, host header, CRLF, WebSocket, CORS, clickjacking, open redirect) | ADA | `hunter-hunt`; OWASP perimeter principle |
| Supply-chain classes (dependency confusion, typosquat, CI/CD poisoning) | ADA | `hunter-hunt`; security-and-hardening supply-chain triage, deepened |
| Cloud IAM escalation, metadata chain, subdomain takeover | ADA | `hunter-hunt`, `hunter-recon`; perimeter principle |
| Parser depth (zip slip, ReDoS, prototype pollution, timing, XXE/deserialization/template) | ADA | `hunter-hunt`; Cloudflare catalogue principle |
| Validator hardening (inventory, guard check, repo-wide secret scan) | ADA | `scripts/validate-pack.py`; found by attacking this pack itself, see GAP-HUNT.md |

## v0.3.0 language lenses and tooling map (principle sources)

| Item | Status | Where |
|---|---|---|
| Rust lens (unsafe soundness, FFI, panic paths, release overflow, Send/Sync, async cancellation, build.rs) | ADA | `hunter-hunt`; principle from Cloudflare security-audit memory-safety/FFI classes |
| Go lens (data race, goroutine leak, math/rand, text/template, defer-in-loop, context, conversion) | ADA | `hunter-hunt`; memory-safety/concurrency principle + security-review checklist |
| C/C++ lens (overflow, UAF, format string, signed-overflow UB) | ADA | `hunter-hunt`; Cloudflare memory-safety principle |
| JVM lens (deserialization, XXE, SpEL/EL, reflection) | ADA | `hunter-hunt`; springboot/quarkus security lenses deepened |
| JS/TS, Python, PHP lenses (prototype pollution, pickle/yaml, type juggling, unserialize) | ADA | `hunter-hunt`; security-review + django/laravel lenses deepened |
| Ruby/Rails lens (strong parameters, YAML.load, ERB, constantize) | ADA | `hunter-hunt`; rails-security lens deepened |
| Mobile lens (deep link, WebView bridge, keychain/keystore) | SEBAGIAN | `hunter-hunt`; Cloudflare desktop/mobile principle, no platform tooling carried |
| Solidity + Move/Solana lenses (reentrancy, oracle, proxy, signer/owner checks) | ADA | `hunter-hunt`; defi-amm-security principle, Move/Solana account-validation added by this pack |
| SQL/shell/config/IaC lens | ADA | `hunter-hunt`; perl-security taint principle generalized |
| Language detection rule (manifests/extensions, unknown-language fallback) | ADA | Router, `hunter-recon`; added by this pack |
| Tooling map per ecosystem with verify-before-claiming rules | ADA | `docs/tooling.md`; tool names/commands are public facts, selection and guard rules added by this pack. No tool is bundled |
| Framework fix recipes per language | TIDAK DIAMBIL | Coding pack territory; this pack hunts, it does not patch |

## Added by this pack (not in sources)

- Hard authorization gate as its own skill with three verdicts.
- Program economics: severity-table pricing, duplicate policy
  driving report speed, anti-informative pre-submission check.
- Combined three-pack activation prompt and trigger set EN+ID,
  including "bug hunter" / "berburu bug".
- Disclosure lifecycle: triage replies, invited retest, retro
  feeding the next scope card.
