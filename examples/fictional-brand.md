# Fictional example: small beauty brand

All names and numbers are invented for illustration.

**Situation.** A beauty brand sells shampoo D2C and through a marketplace into CA, OR,
WA, and ME. It owns the trademark; a contract manufacturer fills the bottles; an
importer brings in caps. Global revenue $3.2M; California sales $410k.

**Triage.** Brand owner: `LIKELY` producer in CA/OR/WA. Contract manufacturer:
`UNLIKELY` for branded packaging. Cap importer: `NEEDS CONFIRMATION` per state
definition. Maine: `NO ACTION YET - MONITOR` (no stewardship organization contracted
at check; do not file to CAA).

**Threshold screen.** California sales under the $1M line, but the exemption is by
application, so verdict is `CONFIRM OBLIGATION FIRST`, not "exempt". Oregon revenue
under $5M screen; Washington near the tonnage line, so weight data still needed.

**Data work.** BOM from `templates/packaging-bom.csv`, aggregate with
`scripts/aggregate_supply.py`, recycled-content evidence requested from the bottle
supplier, ship-to state allocation from the store platform export.

**Deliverable.** Triage table, matrix extract with sources checked 2026-12-25,
state x material totals, methodology statement, gap list. Final obligation and
exemption decisions left to CAA / CalRecycle / counsel.
