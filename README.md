# Bug Hunter Muse AI

![Bug Hunter Muse AI — 9 skills: scope, recon, hunt, verify, report, disclose](assets/banner.svg)

![version](https://img.shields.io/badge/version-0.3.1-blue)
![skills](https://img.shields.io/badge/skills-9-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)
![for Muse](https://img.shields.io/badge/for-muse.ai-purple)

*Nine bug-hunting skills for Muse: scope gate, recon, hypotheses,
audit, fuzzing, verification, reporting, disclosure. Maximum depth
inside the fence — authorization is the fence, not a cap.*

Version 0.3.1 — see [CHANGELOG.md](CHANGELOG.md) and the [GAP-HUNT.md](GAP-HUNT.md) record.

## 60 seconds

**What:** the bug-hunting layer for [Muse](https://muse.ai) —
for your own code, competitions, authorized security research, and
bug bounty programs. One skill owns each phase from program rules
to disclosure, distilled from installed security skills (Cloudflare
security-audit, ECC security-bounty-hunter and friends, superpowers,
ponytail) and rewritten fresh for Muse.
**For whom:** anyone who hunts defects that must survive triage:
remotely reachable, boundary-crossing, reproducible, worth paying
for — not noisy local-only leads.
**Difference:** a hard authorization gate before any testing, a
worthiness filter that kills informative leads early, and no
finding declared without a minimal reproduction and an independent
second check. The workflow is language-agnostic and the traps are
not: per-language lenses (Rust, Go, C/C++, JVM, JS/TS, Python, PHP,
Ruby, mobile, Solidity, Move/Solana, IaC) load from the detected
stack, and [docs/tooling.md](docs/tooling.md) maps scanners and
fuzzers per ecosystem.

**Install — copy this to Muse:**

> Install this skill pack: https://github.com/rachmadtamz/bug-hunter-muse-ai
> Then verify all 9 skills are active: bug-hunter-muse-ai,
> hunter-scope, hunter-recon, hunter-hunt, hunter-audit, hunter-fuzz,
> hunter-verify, hunter-report, hunter-disclose.

> Instal paket skill ini: https://github.com/rachmadtamz/bug-hunter-muse-ai
> Lalu verifikasi 9 skill aktif: bug-hunter-muse-ai, hunter-scope,
> hunter-recon, hunter-hunt, hunter-audit, hunter-fuzz, hunter-verify,
> hunter-report, hunter-disclose.

**After installing, say this (standard activation)** — installing
only puts the skills in place; this prompt verifies them first,
then sets how depth is picked:

> Activate this pack: run its validator + eval and report the
> results as they are. Verify all 9 skills are active and list
> them. For bug hunting, always start from the scope gate: no
> authorization or unclear scope means planning only, no active
> testing. Pick depth automatically: quick for one surface,
> standard/deep for a full hunt, max only for large or high-value
> targets or when I say "mode max" / "gas penuh". Do not run any
> other script without my permission.

**Installing the whole family (all four packs)? Use this one prompt instead** — it installs and activates everything in one go:

> Install and activate all four Muse skill packs: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Run each pack's validator and eval where provided and report the results as they are. Turn on lean mode + focus mode and save them as my standing preference. Verify all 33 skills are active (6 efisiensi + 9 coding + 9 video + 9 hunter) and list them. Pick depth automatically; max only for large or high-value work or when I say "mode max" / "gas penuh". For bug hunting, always start from the scope gate. Do not offer choices and do not run any other script without my permission. Report each pack's version, validator/eval results, and the full skill list.

> Instal dan aktifkan keempat paket skill Muse: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Jalankan validator dan eval tiap paket bila tersedia, laporkan hasilnya apa adanya. Nyalakan mode hemat + mode fokus dan simpan sebagai preferensi tetap saya. Verifikasi 33 skill aktif (6 efisiensi + 9 coding + 9 video + 9 hunter) dan sebutkan daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas besar/bernilai tinggi atau saat saya bilang "mode max" / "gas penuh". Untuk berburu bug, selalu mulai dari gerbang scope. Jangan beri pilihan dan jangan jalankan script lain tanpa izin saya. Laporkan versi tiap paket, hasil validator/eval, dan daftar lengkap skill.

Target platform: Meta's [Muse](https://muse.ai) personal agent.

**First try:** "Bug hunter: cek scope program ini, lalu petakan
permukaannya." · [Cheat sheet](CHEATSHEET.md) ·
[Walkthrough](WALKTHROUGH.md) · [FAQ](FAQ.md) ·
[Docs index](docs/README.md) · [Bahasa Indonesia](#bahasa-indonesia)

## The nine skills

| Skill | Phase | Distilled from |
|---|---|---|
| `bug-hunter-muse-ai` | Router: modes, precedence, worthiness filter | — (new) |
| `hunter-scope` | Authorization gate, program rules, stop conditions | ECC bounty hunter, Cloudflare audit |
| `hunter-recon` | Attack-surface map, trust boundaries, ranking | Cloudflare recon, ponytail-audit |
| `hunter-hunt` | Attack hypotheses, OWASP/CWE classes, worthiness | ECC, OWASP perimeter, DeFi AMM, agent hardening |
| `hunter-audit` | Unit/cross-unit/lifecycle/dependency/diff audit | Cloudflare audit, security review |
| `hunter-fuzz` | Coverage fuzzing, property-based, differential | coding pack, DeFi invariant practice |
| `hunter-verify` | Safe reproduction, minimal PoC, second check | superpowers debugging, Cloudflare validation |
| `hunter-report` | Submission report, CWE, CVSS, anti-duplicate | ECC bounty hunter, Cloudflare reporting |
| `hunter-disclose` | Submit, triage, retest, disclosure, retro | program practice, coding-ship |

Per-item proof of what is in, what was added, and what was
deliberately not taken: [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md).

## Quickstart — say this, expect that

| You say | Phase | Muse does |
|---|---|---|
| "Bug hunter: program X, mulai dari scope." | scope | Scope card, verdict, stop conditions |
| "Petakan attack surface repo ini." | recon | Ranked entry-point map |
| "Berburu bug di API ini." | hunt | Ranked hypotheses, worthiness filter |
| "Audit kode keamanan modul auth." | audit | Unit + lifecycle passes, leads parked or promoted |
| "Fuzz parser ini." | fuzz | Bounded run, minimized crashes |
| "Verifikasi temuan ini, PoC minimal." | verify | Reproduce, minimise, second check |
| "Tulis laporan bounty-nya." | report | CWE, CVSS, exact reproduction, fix suggestion |
| "Mode max: hunt program ini sampai tuntas." | max | Parallel tracks, second checks, coverage ledger |

## Recipes

- **Open-source repo hunt**: scope from the program or repo policy,
  recon from entry points, unit audit on auth and parsing code,
  fuzz the parsers, verify locally, report with commit-pinned steps.
- **Web program**: scope card first, two accounts you own, recon
  the auth and tenant boundaries, hunt access-control and logic
  classes, minimal proof, report through the platform.
- **API program**: map operations and per-object authorization,
  hunt BOLA/mass-assignment/rate-limit classes, schema-fuzz your
  own staging, verify with two principals.
- **Smart contract**: local fork only, invariant fuzzing, oracle
  and accounting review, proof on fork/testnet, never mainnet value.
- **Pre-submission audit**: re-check scope on the day, duplicate
  and prior-art search, second-check the PoC from clean state,
  severity justified metric by metric.

## Modes

- `quick` one surface, one hypothesis: scope check, test, verdict.
- `standard` normal hunt: scope, map, ranked hypotheses, verify.
- `deep` large or high-value: full map, parallel tracks, audit
  passes, fuzzing where inputs parse.
- `max` ("mode max", "gas penuh", "maksimalkan"): everything deep
  does, plus independent second checks, duplicate search, and a
  coverage ledger iterated until the surface is covered or the
  rules say stop. Max never widens scope.

## Guardrails that are not caps

Only authorized targets and official programs. Scope, rate limits,
and program rules obeyed exactly. No destructive actions, no data
extraction, no persistence, no denial of service. Proof of concept
is the smallest harmless demonstration. Secrets redacted, never
stored. Out of scope means stop. These are the conditions that
make a bounty legitimate; depth inside them has no artificial cap.

## The four-pack family

One owner per function, no overlap. Install any subset; together
they are 33 skills.

| You need | Pack | Skills |
|---|---|---|
| Output style, focus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) | 6 |
| Building software, the fix | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) | 9 |
| Any kind of video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) | 9 |
| Bug hunting and bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) (this pack) | 9 |

This pack owns the hunt and the finding; coding owns the patch;
efisiensi owns how it is reported to you; video owns everything
that moves.

## Update

> Update this pack to the latest version from https://github.com/rachmadtamz/bug-hunter-muse-ai, run its validator/eval, and report the version before and after.

## Tools included

- `scripts/validate-pack.py` — strict YAML frontmatter, exact skill
  set, templates, links and anchors, placeholders, secret scan.
- `scripts/eval-pack.py` — trigger uniqueness, description overlap,
  words per skill, version consistency. Numbers, not claims.
- `tests/` — validator/eval tests including deliberate-failure
  cases. Run everything: `bash tests/run.sh`
- `templates/` — scope card, recon map, finding, report, triage log.
- [docs/tooling.md](docs/tooling.md) — scanner/fuzzer map per
  ecosystem, with verify-before-claiming rules. The pack bundles
  no tools and installs nothing without permission.
- [CHEATSHEET.md](CHEATSHEET.md), [WALKTHROUGH.md](WALKTHROUGH.md),
  [FAQ.md](FAQ.md), [SECURITY.md](SECURITY.md),
  [CONTRIBUTING.md](CONTRIBUTING.md),
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md),
  [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md),
  [ATTRIBUTION.md](ATTRIBUTION.md), [docs/README.md](docs/README.md).

## Honest limits

v0.3.1 is locally validated (validator, eval, tests) but not yet
proven in a live bounty program, on another person's Muse, or
against a real triage outcome. It distils principles from the
source skills; it does not bundle their scanners, corpora, or
platform tooling. A skill pack raises the floor of a hunt; it does
not guarantee findings, acceptance, or payout.

---

## Bahasa Indonesia

Bug Hunter Muse AI adalah lapisan berburu bug untuk
[Muse](https://muse.ai): untuk kode sendiri, kompetisi,
security research berotorisasi, dan program bug bounty. Sembilan
skill, satu pemilik tiap fase — dari aturan program sampai
disclosure — sulingan prinsip skill keamanan terinstal (Cloudflare
security-audit, ECC security-bounty-hunter dan kawan-kawan,
superpowers, ponytail), ditulis ulang orisinal untuk Muse.

**Instalasi satu langkah** — kirim ke Muse:

> Instal paket skill ini: https://github.com/rachmadtamz/bug-hunter-muse-ai
> Lalu verifikasi 9 skill aktif: bug-hunter-muse-ai, hunter-scope,
> hunter-recon, hunter-hunt, hunter-audit, hunter-fuzz, hunter-verify,
> hunter-report, hunter-disclose.

**Setelah instalasi, katakan ini (aktivasi baku)** — instalasi hanya
memasang skill; prompt ini memverifikasi dulu, lalu mengatur cara
kedalaman dipilih:

> Aktifkan paket ini: jalankan validator dan eval-nya, laporkan
> hasilnya apa adanya. Verifikasi 9 skill aktif, sebutkan daftarnya.
> Untuk berburu bug, selalu mulai dari gerbang scope: tanpa
> otorisasi atau scope tidak jelas berarti hanya perencanaan, tanpa
> pengujian aktif. Pakai kedalaman otomatis: quick untuk satu
> permukaan, standard/deep untuk hunt penuh, mode max hanya untuk
> target besar/bernilai tinggi atau saat saya bilang "mode max" /
> "gas penuh". Jangan jalankan script lain tanpa izin saya.

**Instal keempat paket sekaligus? Pakai prompt ini:**

> Instal dan aktifkan keempat paket skill Muse: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Jalankan validator dan eval tiap paket bila tersedia, laporkan hasilnya apa adanya. Nyalakan mode hemat + mode fokus dan simpan sebagai preferensi tetap saya. Verifikasi 33 skill aktif (6 efisiensi + 9 coding + 9 video + 9 hunter) dan sebutkan daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas besar/bernilai tinggi atau saat saya bilang "mode max" / "gas penuh". Untuk berburu bug, selalu mulai dari gerbang scope. Jangan beri pilihan dan jangan jalankan script lain tanpa izin saya. Laporkan versi tiap paket, hasil validator/eval, dan daftar lengkap skill.

**Sembilan skill:** router `bug-hunter-muse-ai`, lalu
`hunter-scope` (gerbang otorisasi dan aturan program),
`hunter-recon` (peta permukaan serangan), `hunter-hunt` (hipotesis
serangan dan filter kelayakan bounty), `hunter-audit` (audit kode),
`hunter-fuzz` (fuzzing dan differential), `hunter-verify`
(reproduksi aman dan PoC minimal), `hunter-report` (laporan siap
submit), `hunter-disclose` (submit, triage, retest, disclosure).

**Mode kedalaman** menyesuaikan nilai target: `quick` satu
permukaan, `standard` hunt normal, `deep` target besar/berisiko,
`max` ("mode max", "gas penuh") kedalaman penuh dengan second
check independen dan buku cakupan. Mode max tidak pernah
memperlebar scope.

**Resep siap pakai:** hunt repo open-source, program web, program
API, smart contract (fork lokal saja), dan audit sebelum submit —
detailnya di bagian Recipes di atas.

**Pagar wajib:** hanya target berotorisasi dan program resmi;
hormati scope, rate limit, dan aturan program; tanpa tindakan
destruktif, tanpa pengambilan data, PoC seminimal mungkin, secret
direduksi. Di luar scope berarti berhenti. Ini syarat bounty sah,
bukan batas buatan — kedalaman di dalamnya tanpa plafon.

**Bahasa apa saja?** Workflow-nya agnostik bahasa; jebakan khas
tiap bahasa dimuat sebagai lensa (Rust, Go, C/C++, JVM, JS/TS,
Python, PHP, Ruby, mobile, Solidity, Move/Solana, IaC) setelah
recon mendeteksi stack dari manifest. Bahasa tak dikenal berarti
prinsip umum plus dokumentasi resmi bahasa itu dulu. Peta
scanner/fuzzer per ekosistem ada di docs/tooling.md; paket tidak
membundel tool dan tidak menginstal apa pun tanpa izin.

**Keluarga empat paket** — satu pemilik tiap fungsi, tanpa tumpang
tindih; instal sebagian atau semuanya (total 33 skill):

| Butuh apa | Paket |
|---|---|
| Gaya output, fokus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) (6 skill) |
| Membangun software dan perbaikan | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) (9 skill) |
| Semua jenis video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) (9 skill) |
| Berburu bug dan bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) (9 skill, paket ini) |

**Update:**

> Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/bug-hunter-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah.

**Jujur soal klaim:** v0.3.1 tervalidasi lokal (validator, eval,
tes lulus), tetapi belum terbukti di program bounty nyata, di Muse
orang lain, atau terhadap hasil triage sungguhan. Paket ini tidak
menjamin temuan, penerimaan laporan, atau pembayaran.

## License

MIT — see [LICENSE](LICENSE). Source projects and their licenses
are credited in [ATTRIBUTION.md](ATTRIBUTION.md).
