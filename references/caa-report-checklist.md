# CAA annual supply report prep checklist

For the six CAA states (CA, OR, CO, WA, MN, MD). Maine is separate; do not file Maine
data to CAA. Confirm the exact report type (full vs simplified) and due date in the
CAA Producer Portal for your company; the standard annual date is May 31 for the
prior calendar year.

## Before data collection

- [ ] Producer role confirmed per brand and state (triage verdict recorded)
- [ ] CAA account, Participant Producer Agreement, and state addenda status known
- [ ] Data year fixed (calendar year supplied into each state)
- [ ] Sales source identified: ERP, marketplace reports, distributor sell-through
- [ ] Multi-state allocation method chosen and written down (ship-to state preferred;
      population or revenue allocation only if ship-to data does not exist, labeled)

## Bill of materials

- [ ] Every SKU sold into a covered state listed, including marketplace and D2C
- [ ] Every packaging component per SKU: primary, secondary, shipping, inserts, labels
- [ ] Material per component mapped to current CAA category list
- [ ] Weight per unit measured or supplier-spec, with unit (g/kg/oz/lb) and evidence
- [ ] Estimates flagged with method (reference weight, sample weigh, supplier nominal)
- [ ] Recycled content % with supplier evidence, or blank - never invented
- [ ] Units sold per state reconciled to finance/sales totals

## Aggregation and QA

- [ ] `scripts/aggregate_supply.py` run; zero row errors
- [ ] State x material totals sanity-checked against units and prior year
- [ ] Near-threshold states flagged (revenue and tonnage screens)
- [ ] Outliers explained: new SKU, discontinued SKU, packaging change mid-year
- [ ] Methodology statement drafted: sources, allocation, estimates, exclusions

## Gap and evidence pack

- [ ] Missing supplier weights list with owner and due date
- [ ] Supplier question sheet sent (weight, material spec, recycled content, evidence)
- [ ] Exemption claims listed with basis and whether application/claim is required
- [ ] Questions for CAA / state agency / counsel listed separately from data gaps
- [ ] Backward calendar set: data freeze, internal review, portal entry, submit buffer
      before May 31

## Honest limits

This checklist prepares a report. It does not submit one, does not guarantee CAA or a
state agency accepts the data, categories, exemption, or fee, and is not legal advice.
