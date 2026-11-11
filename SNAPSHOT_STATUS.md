# Snapshot status — Batch 51

Date: 2026-11-11

Result: **LOCAL_RELEASE_CANDIDATE_READY; PUBLIC_BASELINE_UNCHANGED; OWNER_BROWSER_QA_APPROVED; PUSH_PENDING_OWNER_APPROVAL**.

This independent candidate contains all seven approved dashboard views: six
numbered reports and the unnumbered Data Quality & Methodology view. It is
locally validated but has not been pushed, uploaded, dispatched, deployed, or
published by Batch 51.

Batch 48 applies a presentation-only mobile readability correction to Report
01: Power Band Distribution and Equipment Status use compact `k` value-axis
labels, reduced tick density, overlap suppression, and adjusted chart margins
at widths up to 520px. Exact tooltip/data labels, zero baselines, source data,
KPI values, and interactions are unchanged. Batch 47 applies two earlier
presentation-only corrections to the candidate source:
Report 05 now keeps interval labels synchronized with the selected period and
uses zero as the lower growth-ranking bound when all values are nonnegative;
Report 07 scopes operator choices to the selected state and clears an
incompatible state/operator selection before rendering the distribution chart.
Prepared KPI values, aggregation rules, dependencies, and privacy fields are
unchanged.

Batch 49 applied a presentation-only mobile readability correction to Report
05’s BEV Penetration Change chart. Batch 50 applies the approved correction to
both `State Growth Ranking` and `BEV Penetration Change`: explicit rounded
mobile `min`/`max`/`interval` values from the displayed range, compact count/`pp`
labels, sparse ticks, overlap suppression, and adjusted chart margins through
chart widths of 520px and 360px. All 16 state bars, exact tooltip/bar labels,
zero/negative-aware axis bounds, KPI values, prepared data, aggregation rules,
dependencies, and interactions remain unchanged. Candidate checks/builds,
Pages-base build, artifact/privacy/HTTP validation, and KPI reconciliation
passed. The latest browser visual QA was approved by the owner; this status
does not claim a new browser session or deployment.

Batch 51 adds stable unique `id` and `name` attributes to Report 05’s existing
State, Comparison window, and ranking Metric selectors. Their wrapped labels,
values, handlers, reset behavior, layout, charts, KPIs, prepared data,
dependencies, and privacy fields remain unchanged. The source-level Report 05
contract checks all three exact pairs and uniqueness without adding a DOM-test
dependency. Candidate checks/builds, Pages-base build, artifact/privacy/
reconciliation/HTTP validation passed. The latest browser visual QA was
approved by the owner; the browser-level `new-tab-page` navigation warning is
out of scope.

## Public baseline

The existing public repository is
<https://github.com/sonazariso/germany-ev-charging-dashboard>, with the
canonical baseline dashboard at
<https://sonazariso.github.io/germany-ev-charging-dashboard/>. Its verified
baseline commit is `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9`, and the recorded
successful workflow is [Actions run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923).

That verified public baseline currently exposes four routes:

- `#national`
- `#geographic`
- `#urban-rural`
- `#fleet-charging`

The Batch 51 candidate additionally contains `#ev-adoption`, `#operators`,
and `#quality`; those three routes are not claimed as live until a future
owner-approved push, Pages workflow run, and public verification.

## Candidate scope

- Seven dashboard views: National Summary, Geographic View, Urban vs. Rural
  Charging Infrastructure, EV Fleet & Charging Regional Distribution, Regional
  EV Adoption Dynamics, Charging Operator Landscape, and Data Quality &
  Methodology.
- The existing design, navigation, four approved runtime branding files,
  local 16-state map, ECharts `5.6.0`, and GitHub Pages base path are retained.
- Reports 06 and 08 are absent.

## Validation boundary

The candidate’s deterministic preparation contract validates 117,662 equipment
records, 211,253 charging-point slots, 156,155 normal points, 55,098 fast
points, 48 Report 05 rows, 400 BBSR target units from 401 source components,
33 national KBA observations, 7,139 privacy-safe operator rows, and 16 map
features. The operator export retains the approved
`Withheld individual operators` suppression bucket and does not expose
individual or uncertain labels or identifying operator fields.

`npm run check`, the repository-base production build, the Pages-base build,
artifact allow-list, HTTP smoke, route checks, responsive browser checks, and
console review are required release evidence. ECharts `5.6.0` remains
unchanged under the accepted review boundary through `2026-12-04`.
`npm audit` reports one moderate XSS advisory for that runtime dependency; the
suggested `6.1.0` upgrade is breaking and was not included in this candidate.

## Sanitized boundary

The candidate excludes raw workbooks, DuckDB/WAL files, internal reports,
private reference files, source-preparation modules, secrets, personal paths,
34 audited screenshots, three unused icon sizes, and generated `dist/` output.
The exact public data hashes and source notices are in
[`ATTRIBUTION.md`](ATTRIBUTION.md). The project/public-release distinction is
in [`README.md`](README.md).

No Git history was rewritten, the original project remote was not changed, and
no remote action or deployment was performed in Batch 51.
