# Germany EV Charging Analytics

**An end-to-end, source-aware data analytics case study with an interactive public dashboard.**

[**Explore the live dashboard**](https://sonazariso.github.io/germany-ev-charging-dashboard/) · [**Read the case study**](docs/01-project-overview.md) · [**Review data quality & KPIs**](docs/03-data-quality-and-kpis.md)

> **Portfolio scope:** This repository provides the public dashboard, validated *aggregated* data extracts, client-side preparation/validation code, and documentation of the end-to-end analytical work. It does **not** contain the original source-ingestion/ETL scripts, full raw official workbooks, the local DuckDB database, private working records, or the entire original project history. Describing a step here does not imply its internal implementation is shipped here.

## The business question

How does Germany's **published public charging infrastructure** vary geographically and by declared charging power, and how can it be compared responsibly with **registered battery-electric and plug-in hybrid passenger-car stock**? Different publishers, reference dates, geographic keys, and observation grains make a naive count or join misleading. This project addresses those challenges before presenting any chart.

**Data vintage (ISO):** BNetzA `2026-09-30`; KBA `2026-01-01`, `2026-04-01`, `2026-07-01`; BBSR geography `2025-12-31`.

## Results at a glance

| Validated measure | Value | Source / date |
| --- | ---: | --- |
| Charging equipment records | **117,662** | BNetzA register, 30 Sep 2026 |
| Populated charging-point slots | **211,253** | BNetzA register, 30 Sep 2026 |
| Normal slots (≤22 kW maximum declared power) | **156,155** | BNetzA register, 30 Sep 2026 |
| Fast slots (>22 kW maximum declared power) | **55,098** | BNetzA register, 30 Sep 2026 |
| Slots rated ≥150 kW | **40,950** | BNetzA register, 30 Sep 2026 |
| Declared equipment nominal power | **9,215.4173 MW** | BNetzA register, 30 Sep 2026 |
| Registered BEV cars — 16-state sum | **2,362,218** | KBA FZ 27, 1 Jul 2026 |
| Registered BEV cars — official Germany total | **2,365,047** | KBA FZ 27, 1 Jul 2026 |
| Historical BBSR target districts | **400** | BBSR geography, 31 Dec 2025 |

The national KBA total includes a **2,829-BEV `Sonstige` residual** beyond the named 16-state sum. These scopes are not interchangeable. Charging points are neither charging connectors nor proven available/operational sessions. This register is not exhaustive of every publicly accessible charger.

## Dashboard — seven views

| View | Direct link | Analytical purpose |
| --- | --- | --- |
| National Summary | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#national) | National equipment/point counts, point-power distribution, published status, KBA stock history |
| Geographic View | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#geographic) | 16-state map and comparisons, charging-only historical BBSR district drill-down |
| Urban vs. Rural | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#urban-rural) | Charging infrastructure by four BBSR historical settlement types |
| EV Fleet & Charging | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#fleet-charging) | Parallel state-level BEV and charging point distributions, dated composition differences |
| Regional EV Adoption Dynamics | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#ev-adoption) | 16-state KBA BEV/PHEV stock at Jan, Apr and Jul 2026 |
| Charging Operator Landscape | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#operators) | Privacy-screened published operator-label/state distribution |
| Data Quality & Methodology | [Open](https://sonazariso.github.io/germany-ev-charging-dashboard/#quality) | Dates, reconciliation rules, KPI semantics, coverage and limitations |

Six numbered reports plus one unnumbered quality/methodology view are implemented. Reports previously proposed as numbers 06 and 08 are **not** included and must not be advertised as completed.

## From raw evidence to published dashboard

```mermaid
flowchart LR
    A[Official BNetzA / KBA / BBSR workbooks] --> B[Download inventory, profile and verify]
    B --> C[Local DuckDB raw and core layers]
    C --> D[Geography / analytical reconciliation]
    D --> E[Validated aggregate CSV exports]
    E --> F[Deterministic JSON preparation]
    F --> G[React + TypeScript + ECharts dashboard]
    G --> H[GitHub Pages]
```

The first four stages ran in the **separate analytical working project**. The files in this repository start at the approved aggregate CSV contracts, and include their manifest, browser-facing preparation and dashboard source. The live site reads local static JSON and GeoJSON; it makes no direct DuckDB or official-source API requests.

## Documentation — follow the project from start to finish

1. [Project overview, problem and scope](docs/01-project-overview.md)
2. [Official sources, schemas, geography and data lineage](docs/02-data-sources-and-model.md)
3. [Data-quality checks and KPI definitions](docs/03-data-quality-and-kpis.md)
4. [Validated analysis and findings](docs/04-analytical-findings.md)
5. [Dashboard user guide and interactions](docs/05-dashboard-guide.md)
6. [Reproducibility, deployment and public release boundary](docs/06-reproducibility-and-deployment.md)
7. [Implementation timeline and decisions](docs/07-development-journey.md)
8. [Portfolio / interview case study](docs/08-portfolio-case-study.md)
9. [Glossary of important concepts](docs/09-glossary.md)
10. [Next release backlog](docs/10-next-release-backlog.md)

See also [full source and license attribution](ATTRIBUTION.md), [current deployment status](SNAPSHOT_STATUS.md), and [web application instructions](web/README.md).

## Technology

- **Analytics (documented upstream work):** Python, DuckDB, structured SQL, source profiling, data-quality reconciliations and versioned exports.
- **Public application (code included here):** React 19, TypeScript 5.9, Vite 7, Apache ECharts 5.6, Lucide React, Node.js-based export preparation and validation.
- **Delivery:** static JSON/GeoJSON files, GitHub Actions and GitHub Pages.
- **Explored, not published as a workbook:** Tableau Desktop / Tableau Public. No Tableau workbook is claimed as a delivered artifact.

## Run the **public dashboard** locally

```bash
cd web
npm ci
npm run check
npm run dev
```

For a GitHub Pages-path build:

```bash
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
```

These commands reproduce the **public frontend build from the committed aggregate extracts**, not the original official-workbook-to-DuckDB ingestion pipeline. Details and limitations are in [reproducibility](docs/06-reproducibility-and-deployment.md).

## Important interpretation and publication boundaries

This is a **descriptive** dataset and dashboard, not a charging-network census or an assessment of station adequacy. KBA July 2026 registered stock and BNetzA September 2026 infrastructure are non-contemporaneous. BBSR geography is dated December 2025. Operator labels are not verified legal entities; uncertain/personal names are withheld in the public operator export. No utilization, session counts, queue times, energy delivered, real-time availability, demand, causal effects or investment recommendation can be established from these sources alone.

All official source values and map geometry remain under their respective attribution and license terms. See [ATTRIBUTION.md](ATTRIBUTION.md). Project-authored code/documentation are under the included project license.

**Release evidence:** the December 2026 operator-normalization correction was merged in [PR #2](https://github.com/sonazariso/germany-ev-charging-dashboard/pull/2) as commit `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c` and deployed successfully by [GitHub Pages workflow #4](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/48095735510), which completed in 38 seconds. Browser screenshots confirmed the three corrected Report 07 labels and their equipment/charging-point counts. The November seven-view release remains part of the project history: commit `c949a46e931b017fb8024ab6329031c3c357da09` deployed successfully on **13 November 2026** via [Actions run 43405845265](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/43405845265).
