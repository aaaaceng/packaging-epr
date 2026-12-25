<p align="center"><img src="docs/logo.svg" width="180" alt="Packaging EPR package bird mascot"></p>

# US Packaging EPR Readiness: SB 54 & CAA State Report Prep

An AI-agent skill that prepares a brand, importer, distributor, or marketplace seller
for US packaging extended producer responsibility (EPR): California **SB 54** and the
**Circular Action Alliance (CAA)** state programs, plus Maine handled separately.

Consultants charge thousands per year for this preparation. This skill does the
preparation work an agent can verifiably do, and labels what still needs CAA, a state
agency, or counsel to confirm.

## What it does

1. **Producer-role triage** - brand owner, licensee, importer, distributor, retailer,
   marketplace seller; verdict `LIKELY / POSSIBLY / UNLIKELY / NEEDS CONFIRMATION`.
2. **Seven-state matrix** - California, Oregon, Colorado, Washington, Minnesota,
   Maryland, and Maine (separate, not CAA), dated and sourced from official pages.
3. **Threshold and exemption screen** - revenue and tonnage lines, near-threshold
   flags, exemptions that must be applied for rather than assumed.
4. **Packaging bill of materials** - CSV template, one row per SKU x component x state,
   every weight with unit, supplier, and evidence.
5. **Deterministic aggregation** - dependency-free Python script totals weight by
   state x material in kg and lb, with row-level errors instead of silent drops.
6. **CAA supply report prep** - checklist, methodology statement, gap and evidence
   pack, supplier questions, backward calendar to the May 31 report date.

## Quick start

```bash
cp templates/packaging-bom.csv my-bom.csv   # fill one row per SKU x component x state
python3 scripts/aggregate_supply.py my-bom.csv --csv totals.csv --md totals.md
python3 -m unittest discover -s tests
```

Then give your agent `SKILL.md` and ask it to run the workflow for your states.

## Honest limits

- **Not legal advice.** No final obligation, exemption, fee, or acceptance
  determination. Confirm with CAA, the state agency, counsel, or an EPR consultant.
- The agent never logs in to or submits to the CAA Producer Portal or state systems.
- Deadlines, thresholds, and material categories change. The matrix was checked
  2026-12-25 against official sources; verify on the day of use.
- Maine had no contracted stewardship organization at check time, so there is no
  Maine registration route through CAA. Maine data is prepared, not filed.
- Weights are only as good as the evidence behind them. Estimates are labeled.

## License

MIT. See `LICENSE`.
