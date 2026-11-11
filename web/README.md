# Germany EV Charging Analytics — Batch 51 web dashboard

Batch 51 adds stable unique `id` and `name` attributes to the Report 05 State,
Comparison window, and ranking Metric selectors. Their wrapped labels,
selected values, handlers, reset behavior, layout, charts, KPIs, prepared data,
and privacy boundary remain unchanged. The dependency-free Report 05 contract
checks the exact pairs and uniqueness. Candidate checks/builds, the Pages-base
build, artifact/privacy/reconciliation/HTTP validation passed. Browser/Console
QA is unavailable and remains unverified; the browser-level `new-tab-page`
navigation warning is out of scope. Release remains `NO-GO` pending owner
browser QA and approval.

The preceding Batch 50 mobile-readability update to the Report 05 frontend
uses local responsive ECharts options for the State Growth Ranking and BEV
Penetration Change charts through chart widths of 520px and 360px: explicit rounded
value-axis intervals, compact count/`pp` labels, sparse ticks, overlap
suppression, and adjusted chart margins. Zero/negative-aware bounds, exact
tooltip/bar labels, all 16 states, and interactions are unchanged. Candidate
checks/builds, the Pages-base build, artifact/privacy/HTTP validation, and KPI
reconciliation passed. Browser/Console visual QA for the requested widths is
pending and not claimed.

The preceding Batch 48 update to the Report 01 frontend keeps the Power Band
Distribution and Equipment Status charts on local responsive ECharts options
with compact `k` value-axis labels, fewer ticks, overlap suppression, and
adjusted mobile grid margins. Exact tooltip/data labels, zero baselines,
source data, KPI values, and interactions remain unchanged. Browser visual QA
for the requested widths was unavailable in that local pass.

This directory contains the static React/TypeScript/Vite dashboard for the
Batch 51 QA-corrected sanitized release candidate.

## Routes

- `#national` — National Summary
- `#geographic` — Geographic View with charging-only historical district detail
- `#urban-rural` — Urban vs. Rural Charging Infrastructure
- `#fleet-charging` — EV Fleet & Charging Regional Distribution
- `#ev-adoption` — Regional EV Adoption Dynamics
- `#operators` — privacy-safe Charging Operator Landscape
- `#quality` — unnumbered Data Quality & Methodology appendix

Reports 06 and 08 are not implemented.

The Batch 47 QA correction keeps Report 05 interval labels synchronized with
the selected period, uses a zero lower bound for all-nonnegative growth
rankings, and prevents incompatible Report 07 state/operator selections from
producing an empty state chart. It does not change prepared KPI values or the
privacy contract.

## Run and validate

```bash
npm ci
npm run dev
```

To rebuild and validate the browser contract:

```bash
npm run prepare:data
npm run check
npm run build
npm run preview
```

For the GitHub Pages project path:

```bash
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
```

The check runs deterministic data preparation, the Report 04 contract test,
the Report 05 contract test, the Report 07 privacy/reconciliation test, and
TypeScript validation. The browser uses only `public/data/dashboard.json` and
the local 16-state GeoJSON.

## Approved public inputs

The preparation script reads only the sanitized aggregate CSV contracts in the
repository’s dashboard export directory and the local map asset. It validates
their hashes, shapes, dates, expected states, duplicate keys, national/state
reconciliations, BBSR 400/401 relationship, Report 05 48-row state/date
contract, and Report 07 privacy fields before writing the runtime JSON.

The operator contract has one row per public operator bucket × federal state ×
BNetzA date. Individual and uncertain labels are grouped as `Withheld
individual operators`; no source IDs, addresses, coordinates, EVSE IDs, Public
Keys, raw point keys, or personal operator names reach the browser.

## Interpretation boundary

Equipment and point-slot counts remain separate. Power bands use the maximum
valid declared power token per point. KBA values are registered stock, not
sales or registrations. BBSR is a historical charging-only geographic
reference. Ratios, shares, rankings, and stock changes are descriptive and do
not measure utilization, demand, adequacy, reliability, queueing, energy,
shortage, surplus, or causality.

Source dates and detailed attribution are in the root
[`README.md`](../README.md), [`ATTRIBUTION.md`](../ATTRIBUTION.md), and
[`public/data/geo-attribution.md`](public/data/geo-attribution.md).
