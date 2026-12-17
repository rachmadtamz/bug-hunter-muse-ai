# Tooling Map — Scanners, Fuzzers, Dependency Audits

This pack bundles no tools. It directs tools that already exist on
the machine or in the target's own toolchain. Machines differ:
a tool named here may not be installed, and absence is normal.

## Rules that bind every tool run

1. **Verify presence before claiming or using.** Check first
   (`command -v <tool>`, `<tool> --version`, or the ecosystem's own
   probe). Never state a tool ran, or that a target is clean
   because a tool said so, without that check. If the tool is
   absent, say so and fall back to manual audit.
2. **Never install without the user's permission.** Installing a
   scanner, a toolchain, or a dependency is a change to the user's
   machine and supply chain. Propose it, name the source, wait.
3. **Scope binds tools exactly like hands.** Run tools only on
   code and targets inside the scope card. A scanner pointed at
   an out-of-scope host is still out of scope. Respect rate
   limits; prefer local, offline, read-only modes.
4. **Tool output is leads, not findings.** Every hit goes through
   `hunter-verify`: reachable by a real attacker, crosses a
   boundary, minimal reproduction, independent second check.
   Scanner severity is a guess; program severity is priced in
   `hunter-scope`.
5. **Secrets stay redacted.** Secret scanners print locations,
   not values, into notes and reports. Recommend rotation; never
   test a found credential against a live service unless the
   program explicitly allows it.
6. **Bound every run.** Time, iterations, corpus size, network
   requests. Record tool name, version, command, and target
   commit so the run reproduces.

## Cross-ecosystem

| Tool | When | Basic run | Reading the result |
|---|---|---|---|
| Semgrep | Pattern audit of any supported language; custom rules for a confirmed defect's variants | `semgrep scan --config auto <path>` (offline rulesets preferred) | Each match is a candidate sink; trace input to it before believing |
| CodeQL | Deep data-flow questions on a buildable codebase | `codeql database create` then `codeql database analyze` with the language pack | Flow paths are evidence to re-walk by hand; missing build steps mean missing code |
| Trivy | Dependency, container-image, and IaC misconfiguration sweep | `trivy fs <path>`, `trivy image <image>`, `trivy config <path>` | Advisory hits need the dependency-reachability verdict from `hunter-audit` |
| gitleaks | Secret sweep of a repo and its history | `gitleaks detect --source <path> --redact` | Location only in notes; rotation advice, never live testing by default |
| AFL++ / libFuzzer | Coverage-guided fuzzing of native parsers and decoders | Build the harness with sanitizers, seed with valid samples, bound the run | Crash is a lead; minimize, deduplicate by root cause, prove remote reachability |
| Sanitizers (ASan/UBSan/TSan/MSan) | Any native or unsafe code path under test | Compile the test/fuzz build with the sanitizer the defect class needs | A sanitizer report on attacker-reachable input is strong evidence; on local-only input it is usually informative |

## Per ecosystem

| Ecosystem | Tools | When / basic run | Reading the result |
|---|---|---|---|
| Rust | `cargo audit`, `cargo clippy`, `cargo fuzz` (cargo-fuzz), Miri | `cargo audit` for advisories; `cargo clippy -- -W clippy::pedantic` for lint leads; `cargo +nightly fuzz run <target>` for parsers; `cargo miri test` for unsafe code | Clippy warnings are style until tied to input; Miri errors in unsafe code are real soundness leads |
| Go | `govulncheck`, `staticcheck`, `go vet`, race detector, native fuzzing | `govulncheck ./...`; `staticcheck ./...`; `go vet ./...`; `go test -race ./...`; `go test -fuzz=<Name> -fuzztime=<bound>` | govulncheck already does call-graph reachability — still confirm the input path; a race report needs the two goroutines named |
| JS/TS | `npm audit` (or pnpm/yarn equivalent), Semgrep rulesets | `npm audit --omit=dev` for shipped surface | Transitive hits: check whether the vulnerable function is imported and reached |
| Python | `pip-audit`, `bandit` | `pip-audit`; `bandit -r <path>` | Bandit is pattern-level: every hit needs data-flow confirmation |
| Ruby/Rails | `bundler-audit`, `brakeman` | `bundle audit check --update`; `brakeman -q` | Brakeman confidence levels are triage order, not verdicts |
| PHP | `composer audit`, Psalm taint analysis | `composer audit`; `psalm --taint-analysis` | Taint flows are leads; confirm sanitizers on the path |
| JVM | OWASP dependency-check, SpotBugs/FindSecBugs, Semgrep | `dependency-check --scan <path>` | Advisory volume is high; reachability decides |
| C/C++ | `clang-tidy`, `cppcheck`, sanitizers, AFL++/libFuzzer | `cppcheck --enable=all <path>`; sanitizer builds for tests | Static warnings on dead code are noise; prove the path compiles into the shipped binary |
| Solidity | Slither, Foundry invariant tests | `slither <path>`; `forge test` with invariant suites on a local fork | Detector hits need value-flow proof; never test against mainnet value |
| Move / Solana | Move prover where available, Anchor test suites, `cargo audit` for the Rust side | Local validator / test framework only | Account-validation defects are logic, not scanner territory; audit by hand |
| IaC / config | Trivy config, Checkov, `kube-linter`, hadolint | `trivy config <path>`; `checkov -d <path>`; `hadolint Dockerfile` | A misconfiguration is a finding only with the exposure it creates named |

## When no tool is available

Manual audit with the language lenses in `hunter-hunt` is the
fallback, and it is a real one: grep the lens signals, trace
input to sink, compare sibling handlers. State in the coverage
ledger which tools were absent, so "no scanner findings" is
never confused with "scanned and clean".
