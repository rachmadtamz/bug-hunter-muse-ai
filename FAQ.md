# FAQ & Troubleshooting

## What is this, in one sentence?

Nine Muse skills that run a bug hunt from authorization gate to
disclosure — scope, recon, hypotheses, audit, fuzzing,
verification, reporting — for your own code, competitions,
authorized research, and bounty programs.

## How do I install it?

Send Muse the install prompt in [README.md](README.md) or
[CHEATSHEET.md](CHEATSHEET.md). Muse inspects the repo, installs
the nine skills, and verifies they are active. Then send the
standard activation prompt from README ("After installing, say
this"): validator + eval first, scope gate always, automatic
depth. Installed is not activated.

## Does this let me test any target?

No. The pack's first skill is a gate: only official programs,
written authorization, or your own systems. Unclear scope means
planning and public-source reading only. That is not a limitation
of the pack; it is what makes hunting legitimate and payable.

## How is this different from coding-muse-ai?

Coding owns building and fixing; this pack owns hunting and the
finding. A defect headed for a program or disclosure is hunter
territory; the patch and regression test in your codebase are
coding territory. Efisiensi owns output style, focus, and memory;
video-muse-ai owns every kind of video. Four packs, 33 skills, one
owner per function — install any subset.

## A skill did not trigger. Why?

Use an exact phrase from [CHEATSHEET.md](CHEATSHEET.md) ("bug
hunter", "berburu bug", "cek scope", "PoC minimal") or name the
skill ("pakai hunter-audit untuk modul ini"). Mode words ("mode
max", "gas penuh") reach the router.

## Which programming languages does it cover?

The workflow is language-agnostic; the traps are not. Recon
detects the stack from manifests and extensions, then
`hunter-hunt` loads the matching language lens: Rust, Go, C/C++,
JVM, JS/TS, Python, PHP, Ruby/Rails, Swift/Kotlin mobile,
Solidity, Move/Solana, and SQL/shell/IaC. Each lens names the
language's characteristic traps and grep signals. An unfamiliar
language falls back to general principles plus that language's
official documentation — honestly weaker than a native lens,
and stated as such in the coverage ledger.

## Does it include scanners or exploit tooling?

No bundled tools. [docs/tooling.md](docs/tooling.md) maps the
scanners, fuzzers, and dependency audits per ecosystem (Semgrep,
CodeQL, cargo audit/clippy/cargo-fuzz, govulncheck/staticcheck/
race detector/go fuzz, npm audit, pip-audit/bandit,
bundler-audit/brakeman, Trivy, gitleaks, AFL++/libFuzzer,
sanitizers, Slither). Hard rules: Muse verifies a tool is
installed before claiming or using it, never installs without
your permission, scope binds tool runs, and tool output is leads
for verification, not findings.

## Will it guarantee bounties?

No. It raises the floor: fewer informative reports, fewer false
positives, cleaner proofs. Findings, acceptance, duplicates, and
payouts depend on the target and the program.

## Update / uninstall?

Update — copy this to Muse:

> Update this pack to the latest version from https://github.com/rachmadtamz/bug-hunter-muse-ai, run its validator/eval, and report the version before and after.

Uninstall: ask Muse to remove the 9 `hunter-*` skills
plus `bug-hunter-muse-ai` and validate the registry. Nothing else
was installed: no binaries, no daemons, no accounts.

---

## Bahasa Indonesia (ringkas)

**Apa ini?** Sembilan skill berburu bug untuk Muse: gerbang
scope, recon, hipotesis, audit, fuzzing, verifikasi, laporan,
disclosure — untuk kode sendiri, kompetisi, riset berotorisasi,
dan program bug bounty.

**Instal?** Kirim prompt instal di [README.md](README.md), lalu
prompt aktivasi bakunya: validator + eval dulu, gerbang scope
selalu, kedalaman otomatis.

**Boleh menguji target apa pun?** Tidak. Hanya program resmi,
otorisasi tertulis, atau sistem sendiri. Scope tidak jelas berarti
hanya perencanaan.

**Beda dengan paket lain?** Coding pemilik membangun dan
memperbaiki; paket ini pemilik perburuan dan temuan; efisiensi
pemilik gaya output, fokus, dan memory; video pemilik semua jenis
video. Empat paket, 33 skill, tanpa tumpang tindih.

**Bahasa apa saja?** Workflow agnostik bahasa; lensa jebakan khas
dimuat per stack terdeteksi (Rust, Go, C/C++, JVM, JS/TS, Python,
PHP, Ruby, mobile, Solidity, Move/Solana, IaC). Bahasa tak dikenal:
prinsip umum + dokumentasi resmi dulu, diakui lebih lemah.

**Ada scanner bawaan?** Tidak. docs/tooling.md memetakan
scanner/fuzzer per ekosistem; Muse memverifikasi tool terpasang
dulu, tidak menginstal tanpa izin, dan output tool hanya lead.

**Menjamin bounty?** Tidak. Paket ini menaikkan lantai kualitas:
lebih sedikit laporan informative dan false positive, bukti lebih
bersih. Hasil akhir bergantung target dan program.

**Update?** Kirim prompt ini ke Muse:

> Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/bug-hunter-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah.

**Uninstall?** Minta Muse menghapus 9 skill hunter dan
memvalidasi registry.
