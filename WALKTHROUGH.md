# Walkthrough — One Hunt, End to End

A fictional but realistic hunt: an open-source invoicing API with a
public bounty program. Names and findings are invented; the shape
of the work is the point.

## 1. Scope (`hunter-scope`)

The program page lists `api.example-invoices.test` and the public
repo, forbids automated scanning against production, allows test
accounts, pays by severity, and closes missing-header reports as
informative. The scope card records all of it, plus stop
conditions: no other tenants' data, rate cap respected, staging
preferred for noisy checks. Verdict: **in scope**, staging first.

## 2. Recon (`hunter-recon`)

Entry points mapped: auth endpoints, invoice CRUD, PDF export,
webhook receiver, file upload for logos. Trust boundaries: session
auth, per-account invoice ownership, webhook signature check.
Assets: other accounts' invoices and payment details. Ranking puts
invoice ownership first — hand-rolled check, high asset value,
reachable by any registered account.

## 3. Hunt (`hunter-hunt`)

Top hypothesis: object-level authorization on invoice export is
weaker than on invoice read (sibling handlers often differ).
Second: webhook signature comparison is not constant-time or
skips verification when a header is absent. Parked as informative
per program rules: missing security headers, version banner.

## 4. Audit (`hunter-audit`)

Unit pass on the export handler: it loads the invoice by id and
checks the session, but not ownership — the read handler checks
both. Cross-unit pass confirms no middleware adds the missing
check. Webhook lead dies here: signature verification is present
on every path. Ledger updated: one candidate promoted, one killed
with evidence.

## 5. Fuzz (`hunter-fuzz`)

The PDF export takes a template name; a bounded local fuzz of the
name parser finds no traversal, only a clean rejection. Recorded
as coverage, not a finding.

## 6. Verify (`hunter-verify`)

Two accounts the hunter owns. Account B exports account A's
invoice by id: succeeds. Minimised to one request. Innocent
explanations attacked: no sharing feature exists, program rules
do not bless cross-account access, staging matches production
version. Impact measured: read-only export of another account's
invoice including payment details; no write access. A fresh
second check reproduces from the evidence pack alone. Verdict:
**confirmed**.

## 7. Report (`hunter-report`)

Title names defect, component, impact. CWE-862 (missing
authorization) with the object-level angle explained, CVSS scored
from measured impact and mapped to the program's table, numbered
reproduction from clean accounts, redacted requests, suggested
fix (reuse the read handler's ownership check) plus the regression
test. Duplicate search: disclosed reports mention invoice read,
not export; the difference is stated in the report.

## 8. Disclose (`hunter-disclose`)

Scope re-checked on submission day, still in scope, still
reproduces. Submitted once with the evidence pack. Triage asks
one question; answered with a cleaner step list. Fix lands;
invited retest confirms export now returns 403 for account B and
sibling endpoints hold. Retro: sibling-handler comparison paid
again; next hunt ranks export/download/share endpoints higher.
