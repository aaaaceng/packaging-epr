---
name: packaging-epr
description: US Packaging EPR Readiness for SB 54 and Circular Action Alliance state supply report prep. Triage producer role, check seven-state matrix, build packaging bill of materials, aggregate weight by state and material, and prepare a CAA annual supply report evidence pack. Not legal advice.
---

# US Packaging EPR Readiness: SB 54 & CAA State Report Prep

Use when a brand, importer, distributor, retailer, or marketplace seller sells packaged
goods into California, Oregon, Colorado, Washington, Minnesota, Maryland, or Maine and
needs to prepare packaging extended producer responsibility (EPR) registration or an
annual supply report.

## Hard limits

- This skill prepares data and questions. It is **not legal advice** and never gives a
  final obligation, exemption, fee, or registration-acceptance determination.
- Never log in to, submit to, or impersonate a producer in the CAA Producer Portal,
  CalRecycle PEPRS, or any state system.
- Verify every deadline, threshold, material category, and fee against the official
  source in `references/state-matrix.md` on the day of use. The matrix was checked
  2026-12-25 and programs change.
- Maine is separate: as checked, no stewardship organization was under contract, so
  there was no Maine registration route through CAA. Do not file Maine data to CAA.

## Workflow

1. **Producer-role triage.** Identify, per state and brand: brand/trademark owner,
   licensee, manufacturer, importer of record, first distributor, retailer, and
   marketplace seller. Record who has a US/state presence. Output only
   `LIKELY / POSSIBLY / UNLIKELY / NEEDS CONFIRMATION` with the fact that drives it.
2. **State matrix check.** Read `references/state-matrix.md`. For each state sold into,
   record statute, agency, PRO, registration status, next report date, fee status,
   small-producer line, source URL, and check date. Flag passed deadlines as
   "register/report now and confirm late process", never as "too late, do nothing".
3. **Threshold and exemption screen.** Compare global revenue, in-state sales, and
   in-state covered weight with the matrix line. Mark near-threshold cases. Note where
   an exemption must be applied for rather than assumed (California).
4. **Packaging bill of materials.** Fill `templates/packaging-bom.csv`: one row per
   SKU x component x state. Every weight needs a unit, supplier, and evidence pointer.
   Label estimates as estimates; never present a guessed weight as measured.
5. **Aggregate.** Run `scripts/aggregate_supply.py` to total weight by state x material
   in kg and lb, with row-level errors. Reconcile totals back to units sold.
6. **CAA supply report prep.** Follow `references/caa-report-checklist.md`: methodology
   statement, material-category mapping to the current CAA list, recycled-content
   evidence, allocation method for multi-state sales, gap list, and supplier questions.
7. **Evidence pack.** Deliver: triage table, state matrix extract with sources and
   check date, BOM, aggregated supply table (CSV + Markdown), methodology statement,
   gap/evidence list, and dated next actions. State plainly what still needs CAA,
   the state agency, counsel, or an EPR consultant to confirm.

## Output verdicts

Use readiness verdicts only: `READY TO REGISTER`, `READY TO REPORT`,
`DATA GAPS FIRST`, `CONFIRM OBLIGATION FIRST`, `NO ACTION YET - MONITOR` (Maine).
Never write "compliant" or "exempt" as a final determination.
