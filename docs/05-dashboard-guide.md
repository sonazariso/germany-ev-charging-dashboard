# 05 — Dashboard user guide and report contracts

[← Findings](04-analytical-findings.md) · [Next: reproduce/deploy →](06-reproducibility-and-deployment.md)

**Open the public web application:** https://sonazariso.github.io/germany-ev-charging-dashboard/

The site is a responsive, static React/TypeScript/Vite application with ECharts visualizations, hash-based navigation and one local 16-state GeoJSON asset. The browser reads `web/public/data/dashboard.json` and local map geometry; it does not connect to original XLSX sources, DuckDB, charging APIs or live telemetry.

## Seven implemented views

| Route | Dashboard view | What users can learn | Important boundary |
| --- | --- | --- | --- |
| `#national` | **01 — National Summary** | Published equipment and point-slot counts, power mix, source statuses and KBA national stock history | Equipment/points are different units; source status is not uptime |
| `#geographic` | **02 — Geographic View** | State map and comparisons across 16 federal states; charging-only BBSR historical district detail | BBSR district data do not have district polygons or vehicle-stock ratios |
| `#urban-rural` | **03 — Urban vs. Rural Charging Infrastructure** | Four historical BBSR settlement types and charging composition | Geographic stand 2025; charging snapshot 2026 |
| `#fleet-charging` | **04 — EV Fleet & Charging Regional Distribution** | 16-state BEV and charging-slot distributions and descriptive share differences | Fixed, different KBA/BNetzA dates; no sufficiency interpretation |
| `#ev-adoption` | **05 — Regional EV Adoption Dynamics** | State BEV/PHEV registered stock and stock change across Jan/Apr/Jul 2026; state and period selectors | Stock ≠ sales; compare the same geography and dates |
| `#operators` | **07 — Charging Operator Landscape** | Privacy-screened operator-label/state aggregates; searchable, sortable and filterable | Source labels ≠ unique legal entities; uncertain/personal operators withheld |
| `#quality` | **Data Quality & Methodology** | Audit summary, source timestamps, key definitions and evidence limitations | Unnumbered reference view; not an additional numbered report |

**Report numbers 06 and 08 are not published.** The nonconsecutive numbering is deliberate in the current release; do not count unused numbers as delivered reports.

## Suggested walkthrough for an interviewer

1. **Start at National Summary.** Point out 117,662 equipment versus 211,253 populated charging-point slots, then explain the four non-overlapping declared-power bands.
2. **Move to Geographic.** Use the state map/selection to demonstrate filtering at a defined 16-state grain. Explain why historical BBSR district results cannot be directly interpreted as a KBA vehicle-stock bridge.
3. **Open EV Fleet & Charging.** Compare absolute stock and point counts with composition differences. Emphasize that the dates are 91 days apart and this is a descriptive comparison.
4. **Open EV Adoption.** Switch among the three KBA dates to explain *stock levels* and same-state changes rather than new registrations.
5. **Open Urban vs. Rural.** Explain why within-category fast share is not the same as overall access or demand.
6. **Open Operators.** Show the fixed privacy bucket and the difference between operator-source labels and verified company entities.
7. **Finish at Data Quality & Methodology.** Demonstrate where the dashboard discloses caveats, reconciliation and provenance.

## Interactions and screen design

The published UI includes hash-based report navigation; state selection by map/table on the geographic page; BBSR category controls; metric toggles and sortable comparisons; KBA period/state filters; operator/state filters with safe reset behavior; hover tooltips with precise values; and responsive/mobile chart adjustments. Disabled or incompatible report combinations are handled within the frontend.

The dashboard is explicitly **static**. Date labels communicate source observation dates, not a live-refresh timestamp. A successful GitHub Pages build does not constitute a new official-source download.

## Troubleshooting a local copy

From `web/`, run `npm ci`, `npm run check`, and `npm run dev`. For the production output, build with the Pages base path and use `npm run preview`. The preparation step reads the relative `data/exports/dashboard/` CSVs and checks source contracts before generating the JSON. See [reproducibility](06-reproducibility-and-deployment.md).
