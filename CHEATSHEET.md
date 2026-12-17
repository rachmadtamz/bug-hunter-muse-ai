# Cheat Sheet — Bug Hunter Muse AI

One page. Every phase, trigger, and mode. English and Indonesian work.

## Install (copy, paste to Muse)

> Install this skill pack: https://github.com/rachmadtamz/bug-hunter-muse-ai
> Then verify all 9 skills are active: bug-hunter-muse-ai,
> hunter-scope, hunter-recon, hunter-hunt, hunter-audit, hunter-fuzz,
> hunter-verify, hunter-report, hunter-disclose.

## Activate (copy, paste to Muse after installing)

> Activate this pack: run its validator + eval and report the
> results as they are. Verify all 9 skills are active and list
> them. For bug hunting, always start from the scope gate: no
> authorization or unclear scope means planning only, no active
> testing. Pick depth automatically: quick for one surface,
> standard/deep for a full hunt, max only for large or high-value
> targets or when I say "mode max" / "gas penuh". Do not run any
> other script without my permission.

All three packs installed? Use the combined activation prompt in
[README.md](README.md) instead.

## Phase → skill → trigger words

| Phase | Skill | Say (EN / ID) |
|---|---|---|
| Router, depth, worthiness | `bug-hunter-muse-ai` | "bug hunter", "berburu bug", "bug bounty", "mode max" |
| Scope and authorization gate | `hunter-scope` | "cek scope", "safe harbor", "aturan bounty", "out of scope" |
| Attack-surface map | `hunter-recon` | "recon", "attack surface", "peta permukaan serangan" |
| Attack hypotheses | `hunter-hunt` | "hipotesis serangan", "OWASP", "bounty-worthy", "IDOR" |
| Source audit | `hunter-audit` | "audit kode keamanan", "unit review", "whole repo audit" |
| Fuzzing | `hunter-fuzz` | "fuzzing", "property-based", "differential testing" |
| Verify and PoC | `hunter-verify` | "verifikasi temuan", "PoC minimal", "false positive" |
| Report | `hunter-report` | "tulis laporan bounty", "CVSS", "CWE", "anti duplicate" |
| Submit and disclose | `hunter-disclose` | "submit temuan", "triage", "retest", "disclosure timeline" |

## Depth modes

| Say | Mode | What happens |
|---|---|---|
| (nothing) | auto | Depth from target value × surface × program strictness |
| "quick", "cepat saja" | quick | One surface, one hypothesis, verdict |
| "standard", "biasa saja" | standard | Scope, map, ranked hypotheses, verify |
| "deep", "mendalam" | deep | Full map, parallel tracks, audit passes, fuzzing |
| "mode max", "gas penuh" | max | Second checks, duplicate search, coverage ledger |
| "stop max", "normal mode" | auto | Back to automatic depth |

Max never widens scope. Depth works harder inside the fence.

## First commands to try

1. "Bug hunter: cek scope program ini dulu." → scope card + verdict.
2. "Petakan attack surface repo ini." → ranked entry-point map.
3. "Berburu bug di modul auth, mode deep." → hypotheses + audit.
4. "Verifikasi temuan ini, PoC seminimal mungkin." → second check.
5. "Tulis laporan bounty-nya, CVSS dibenarkan per metrik." → report.

## Languages and tooling

Recon detects the stack from manifests; the matching language
lens loads (Rust, Go, C/C++, JVM, JS/TS, Python, PHP, Ruby,
mobile, Solidity, Move/Solana, IaC). Unknown language: general
principles + official docs first. Scanner/fuzzer map:
[docs/tooling.md](docs/tooling.md). Tools are verified installed
before use, never installed without permission, and their output
is leads, not findings.

## Rules that never bend

- Authorized targets and official programs only; scope, rate
  limits, and program rules obeyed exactly.
- No destructive actions, no data extraction, no persistence, no
  denial of service. Minimal harmless proof only.
- Secrets redacted, never stored or echoed.
- No finding confirmed without reproduction and a second check.
- Out of scope means stop and report, not one quick check.
