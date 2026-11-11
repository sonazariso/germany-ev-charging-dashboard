# Germany EV Charging Analytics — Batch 51 release candidate

An interactive, descriptive dashboard for Germany’s published charging
register and registered electric-vehicle stock.

**Local candidate status:** all seven approved dashboard views are implemented
and validated locally: six numbered reports plus the unnumbered Data Quality &
Methodology view. Batch 47 also applies the validated Report 05 interval/axis
presentation corrections and the Report 07 incompatible-filter correction.
The public GitHub Pages baseline remains the earlier four-route release until
a future owner-approved push and deployment.

Batch 51 adds stable unique `id` and `name` attributes to Report 05’s existing
State, Comparison window, and ranking Metric selectors. Their wrapped visible
labels, selected values, handlers, reset behavior, layout, charts, KPIs, data
contracts, and privacy boundary remain unchanged. The dependency-free Report
05 contract checks all three exact pairs and uniqueness. Candidate checks,
builds, Pages-base build, artifact/privacy/reconciliation/HTTP validation
passed. The latest browser visual QA was approved by the owner; the
browser-level `new-tab-page` navigation warning remains out of scope. Release
preparation is complete locally and remains pending explicit push approval.

Batch 48 adds a presentation-only mobile readability correction to Report 01:
the Power Band Distribution and Equipment Status charts use compact `k` axis
labels, fewer ticks, overlap suppression, and adjusted mobile grid margins at
widths up to 520px. Exact tooltips/data labels, zero baselines, KPI values,
source data, and interactions remain unchanged. Browser visual QA was
unavailable in this local pass and is not claimed.

Batch 49 added a presentation-only mobile readability correction to Report 05’s
BEV Penetration Change chart. Batch 50 extends the approved correction to both
that chart and State Growth Ranking: mobile options now use explicit rounded
value-axis intervals from the displayed range, compact count/`pp` labels,
sparse ticks, overlap suppression, and narrower grid margins through chart
widths of 520px and 360px. Zero/negative-aware bounds, exact tooltips/bar
labels, all 16 state bars, KPI values, source data, and interactions remain
unchanged. Candidate checks/builds, the Pages-base build, artifact/privacy/HTTP
validation, and KPI reconciliation passed. The latest browser visual QA was
approved by the owner; this local release-preparation pass does not claim a
new browser session.

**Public baseline:** [repository](https://github.com/sonazariso/germany-ev-charging-dashboard)
· [dashboard](https://sonazariso.github.io/germany-ev-charging-dashboard/)

## Project boundary

This repository is an independent sanitized dashboard snapshot. It contains
the static React/TypeScript application, validated aggregate extracts, a local
16-state map, source notices, approved branding, and the manual GitHub Pages
workflow. It is not the complete private analytics project: raw workbooks,
DuckDB objects, internal reports, private reference material, source-ingestion
modules, and the original development history are intentionally excluded.

Reports 06 and 08 are not included. The browser reads the prepared
`web/public/data/dashboard.json` and local GeoJSON; it does not connect to
DuckDB, raw workbooks, or an external API.

## Reports and routes

The seven approved dashboard views are:

| Report | Hash route | Scope |
| --- | --- | --- |
| National Summary | `#national` | BNetzA equipment, point-slot, power-band, status, and national KBA history measures. |
| Geographic View | `#geographic` | 16-state map and comparison plus a charging-only historical BBSR district drill-down. |
| Urban vs. Rural Charging Infrastructure | `#urban-rural` | Four historical BBSR settlement-structural types and charging technology mix. |
| EV Fleet & Charging Regional Distribution | `#fleet-charging` | 16-state registered BEV and charging-point distributions with descriptive share differences. |
| Regional EV Adoption Dynamics | `#ev-adoption` | KBA BEV/PHEV registered-stock changes for January, April, and July 2026. |
| Charging Operator Landscape | `#operators` | Privacy-screened operator-label/state aggregates from the published BNetzA register. |
| Data Quality & Methodology | `#quality` | Source dates, reconciliations, KPI definitions, privacy boundaries, and methodological limitations. |

The six numbered reports are the first six rows; `#quality` is an unnumbered
dashboard view and does not create a new report or KPI.

## Official sources and dates

| Source | Date / stand | Dashboard use |
| --- | --- | --- |
| Bundesnetzagentur (BNetzA), Ladesäulenregister | `2026-09-30` | Equipment, populated point slots, declared power, status, state and operator aggregates. |
| Kraftfahrt-Bundesamt (KBA), FZ 27 | `2026-01-01`, `2026-04-01`, `2026-07-01` | Registered passenger-car, BEV and PHEV stock at national/state grains. |
| Bundesinstitut für Bau-, Stadt- und Raumforschung (BBSR), 2025 reference tables | Geographic stand `2025-12-31` | Historical four-category charging-only district classification. |
| DeutschlandGeoJSON / GIS-DATA (DIVA-GIS) | Local low-resolution geometry | 16-state visualization only; metrics are not inferred from geometry. |

Required source notices, changed-data statements, licenses, and exact file
hashes are in [`ATTRIBUTION.md`](ATTRIBUTION.md) and
[`web/public/data/geo-attribution.md`](web/public/data/geo-attribution.md).

## Methodology and KPI boundaries

- Equipment records and charging-point slots are separate grains. The
  validated snapshot reconciles **117,662 equipment records** and **211,253
  populated charging-point slots**.
- Point power is classified once using the maximum valid value parsed from a
  point’s declared power tokens: normal `≤22 kW`, fast `>22 and <150 kW`, high
  power `≥150 and <350 kW`, and ultra-fast `≥350 kW`. The result is **156,155
  normal** and **55,098 fast** point slots, including **40,950 at least
  150 kW** and **6,950 at least 350 kW**.
- State comparisons use dated KBA `2026-07-01` stock and BNetzA `2026-09-30`
  infrastructure. State shares are composition measures, not infrastructure
  adequacy measures.
- Report 05 uses 48 rows: 16 named states × three KBA dates. BEV penetration
  is `BEV stock / passenger-car stock × 100`; change percentages use the
  earlier stock; contribution is each state’s BEV change divided by the
  16-state BEV change. Official `Deutschland` and the `Sonstige` residual are
  reconciled separately and never assigned to a named state.
- The district drill-down reconciles **400 historical BBSR target units from
  401 source components**. It is charging-only, has no district geometry, and
  does not publish a district BEV-to-charger ratio. Shared KBA Trier code
  `07211` is not allocated or duplicated.
- Report 07 uses the exact trimmed raw `Betreiber` label × state × snapshot
  grain internally. Before public generation, individual and uncertain labels
  are grouped under **Withheld individual operators**. The public export has
  **7,139 rows**, **5,756 buckets**, and withholds **12,867 equipment** and
  **19,936 point slots**. It contains no equipment IDs, addresses,
  coordinates, EVSE IDs, Public Keys, display names, or personal operator
  names. Visible labels are not asserted to be unique legal entities.

The preparation script and the committed export manifest validate dates, field
shapes, state membership, duplicate keys, national/state totals, the 33-row
KBA history, the 48-row Report 05 contract, the 400/401 BBSR reconciliation,
operator privacy fields, and the 16 map features.

## User guide

Open a hash route from the dashboard shell. Use the state selector and map/table
rows in Geographic View, the BBSR category controls in Urban vs. Rural, the
metric toggle and sortable table in Fleet & Charging, period/state controls in
EV Adoption, and the operator/state selectors, search, sort, and reset controls
in Charging Operator Landscape. `#quality` provides the evidence and
interpretation boundary for Reports 01–05 and 07.

All routes use hash navigation, so they work from the repository root and the
GitHub Pages project path. The candidate preserves the base path
`/germany-ev-charging-dashboard/` in the manual workflow. The production
artifact is allow-listed to the HTML, one hashed JS bundle, one hashed CSS
bundle, prepared JSON, local GeoJSON, the geometry notice, and four direct
branding files.

## Local setup and checks

```bash
cd web
npm ci
npm run check
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
```

For local interaction, run `npm run dev`. To inspect the production artifact,
run `npm run preview` after the build. The check includes the deterministic
data preparation, Report 04 contract test, Report 05 contract test, Report 07
privacy/reconciliation test, and TypeScript validation.

The dependency set is unchanged: React `19.1.1`, TypeScript `5.9.3`, Vite
`7.3.7`, ECharts `5.6.0`, and Lucide React `0.468.0`. The accepted ECharts
review boundary remains `2026-12-04`; no dependency upgrade is part of this
candidate.

## Limitations

- The BNetzA register is a published notification register, not a census of
  every publicly accessible charger. A point slot is not a connector count,
  and status is a snapshot label rather than uptime.
- BNetzA infrastructure and KBA stock dates differ. The BBSR classification
  has a separate 2025 geographic stand. Cross-source ratios, rankings and
  shares are descriptive only.
- Registered stock changes are not registrations, sales, demand or causal
  effects. The dashboard does not measure utilization, sessions, energy,
  queue times, reliability, real-time availability, shortage, surplus,
  adequacy, investment need, or grid impact.
- The 16-state regional scope excludes `Sonstige`; it must not be silently
  combined with named-state totals. Provisional geographic mappings remain
  visible as quality caveats.
- Operator names are not normalized into legal entities. The privacy screen is
  conservative and may withhold small sole proprietorships or uncertain
  organization labels.

## License and attribution

Project code and documentation are provided under the included
[MIT License](LICENSE). Official datasets, derived extracts, map geometry, and
branding retain their separate terms; MIT does not expand those rights. See
[`ATTRIBUTION.md`](ATTRIBUTION.md) for BNetzA CC BY 4.0, KBA and BBSR
DL-DE/by-2.0, GeoJSON Unlicense, derived-data notices, and branding evidence.

The public baseline and the local Batch 51 candidate are deliberately
different release states: the earlier public commit remains available at the
links above, while this candidate is prepared for a future owner-approved
publication step. No push or deployment was performed for Batch 51.
