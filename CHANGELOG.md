# Changelog

## 0.3.1 — 2026-12-17
- Family and community release; no skill or trigger changes.
  README (EN+ID) now presents the four-pack family
  (efisiensi, coding, video, bug hunter — 33 skills) with a
  need-to-pack table and one identical install + activation
  prompt for all four packs, replacing the old three-pack
  prompt; update prompts added to README and FAQ (EN+ID).
  New CONTRIBUTING.md, CODE_OF_CONDUCT.md, issue templates
  (with a hard rule: never report a third-party target's
  vulnerability in a public issue; redact secrets), pull
  request template, and Dependabot for GitHub Actions.
  Banner at assets/banner.svg. Release notes ready to paste
  in RELEASE-v0.3.1.md. Validator inventory and eval required
  files cover every new file.

## 0.3.0 — 2026-12-17
- Language lenses and tooling map. The workflow was already
  language-agnostic; the traps were not. `hunter-hunt` gains
  per-language lenses with characteristic traps and grep
  signals: Rust, Go, C/C++, JVM, JS/TS, Python, PHP, Ruby/Rails,
  Swift/Kotlin mobile, Solidity, Move/Solana, SQL/shell/IaC.
  Router and `hunter-recon` detect the stack from manifests and
  extensions and load the matching lens; unknown languages fall
  back to general principles plus official documentation, stated
  honestly. New `docs/tooling.md` maps scanners, fuzzers, and
  dependency audits per ecosystem (Semgrep, CodeQL, cargo
  audit/clippy/cargo-fuzz, govulncheck/staticcheck/race/go fuzz,
  npm audit, pip-audit/bandit, bundler-audit/brakeman, Trivy,
  gitleaks, AFL++/libFuzzer, sanitizers, Slither) under hard
  rules: verify a tool is installed before claiming or using
  it, never install without permission, scope binds tool runs,
  tool output is leads not findings. The pack still bundles no
  tools. Language fixtures hunted statically by independent
  hunters: Rust 12/12 planted bugs, Go 11/11, zero false
  positives in both, bonus findings beyond the key; record and
  limits in GAP-HUNT.md. Validator inventory and eval required
  files cover the new doc.

## 0.2.0 — 2026-12-17
- Gap hunt release; full record in GAP-HUNT.md. Hunting fixtures:
  14/14 planted bugs + 3 real bonus findings, held-out 5/5, zero
  false positives. Thirteen validator/eval bypasses found and
  closed, each now a permanent deliberate-failure test: per-skill
  guard-word and body-size checks, exact file inventory,
  repo-wide secret scan (Slack, JWT, password/API-key assignment,
  GitHub PAT, Google API key shapes), wider injection and
  placeholder patterns, minimum sizes for docs and templates,
  trigger normalization in eval. Trigger collisions with the
  sibling packs fixed (hunter-audit territory marker and
  security-check claims, router releases bare depth words,
  hunter-fuzz not-for-fixing). Attack catalogue deepened:
  identity protocols, protocol edge, supply chain, cloud IAM,
  parser depth; five new audit passes and four new recon sources.

## 0.1.0 — 2026-12-17
- First release. Nine hunter skills, one owner per phase: router,
  scope gate, recon, hunt, audit, fuzz, verify, report, disclose.
  Distilled from installed security skills (ECC
  security-bounty-hunter/security-review/perimeter/DeFi/agent
  hardening, Cloudflare security-audit, agent-skills hardening,
  superpowers systematic-debugging, ponytail-audit, REA bounded
  inspection) and rewritten original; per-item coverage in
  SOURCE-COVERAGE.md. Hard authorization gate, worthiness filter,
  minimal-PoC verification with independent second check,
  anti-duplicate reporting. README with install and standard
  activation prompts (single pack and combined three-pack),
  recipes, full Bahasa Indonesia section; CHEATSHEET, WALKTHROUGH,
  FAQ, SECURITY, templates, validator, eval, and tests with
  deliberate-failure cases.
