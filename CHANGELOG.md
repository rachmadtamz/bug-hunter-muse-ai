# Changelog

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
