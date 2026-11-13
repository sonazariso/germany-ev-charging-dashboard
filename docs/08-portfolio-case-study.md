# 08 — Portfolio case study | Germany EV Charging Analytics

[← Development journey](07-development-journey.md) · [Next: glossary →](09-glossary.md)

## One-minute overview

**Goal:** Make Germany's published charging infrastructure understandable and compare it carefully with official registered EV stock, without exaggerating source coverage or crossing data grains.

**Approach:** Examine three independent official data domains (BNetzA infrastructure, KBA FZ 27 vehicle stock, BBSR historical settlement geography), preserve original details in a local analytical model, validate geographic boundaries and reconciliation, publish a subset of defensible KPIs, and build an interactive dashboard from privacy-safe aggregate extracts.

**Output:** A responsive seven-view React/TypeScript/ECharts dashboard deployed on GitHub Pages, accompanied by transparent methodology, KPI definitions, source attribution and data-quality evidence.

[**Live interactive dashboard**](https://sonazariso.github.io/germany-ev-charging-dashboard/) · [**Repository overview**](../README.md)

## End-to-end skills demonstrated

| Area | What this project demonstrates |
| --- | --- |
| **Requirements & analytical framing** | Define relevant business questions, scope, unsupported assumptions and evidence thresholds before designing charts |
| **Source discovery & profiling** | Work with official German XLSX sources, dated inventories, worksheet roles and checksum-controlled lineage |
| **Data modeling & SQL reasoning** | Separate equipment versus point grains; KBA stock/date grains; cautious dimension relationships; aggregate-before-join logic |
| **Data quality & governance** | Reconcile counts and denominators, validate geographic keys, preserve residuals and provisional mappings, gate KPI publication |
| **Analytics** | Power-band segmentation, stock/penetration changes, state comparisons, BBSR historical charging-only categories, evidence-based interpretation |
| **Frontend data engineering** | Deterministic aggregate CSV-to-JSON preparation, validation contracts, privacy-safe data exports |
| **Visualization & communication** | Responsive interactive charts, geographic map, seven report views, prominent reference dates and quality/methodology explanations |
| **Deployment & documentation** | GitHub Actions, static GitHub Pages distribution, licensing/attribution, clear reproduction boundary |

## A concrete challenge: why the naive join was wrong

The BNetzA register has **117,662 equipment rows** but **211,253 populated charging-point slots**. An equipment row can describe multiple points, so joining equipment to point records without pre-aggregation would multiply equipment totals and nominal power. The solution was to compute equipment and point measures separately and reconcile them at the requested reporting grain. A second problem was a shared Trier KBA registration-region key: counting the KBA stock once per source component would double-count stock, so infrastructure was aggregated to the shared region before joining.

## A second challenge: defend what the metric means

The KBA July 2026 16-state BEV stock totals **2,362,218** while the BNetzA September 2026 register contains **211,253** populated point slots. The calculation **≈11.18 BEVs per registered point slot** is easy, but it cannot prove shortage or adequate capacity: source dates differ, registry coverage is incomplete and user demand, uptime, queueing and charger utilization are not supplied. Therefore the metric was classified as *context-only*, with both dates and caveats attached.

## Why the delivery architecture changed

The project initially explored **Tableau** as a publication target. Data contracts, a semantic design and presentation preparation were completed, but no publishable Tableau workbook was produced through the available authoring setup. A **static React/TypeScript/ECharts application** instead provided a controlled, testable, publicly accessible output from the validated extracts. This is a decision based on delivery constraints, not a claim that Tableau was completed.

## Interview-friendly closing statement

> This project taught me that the hardest part of a dashboard is often not drawing charts: it is defining reliable measures across different data sources, dates and geographic grains. I preserved the source-level distinction between charging equipment and points, validated reconciliations and published only interpretations the available data can support. The final result is an interactive dashboard with explicit methodological boundaries.

### Scope disclosure

The repository publishes the frontend, validated aggregate CSVs, data preparation code and documentation of the full workflow. The original raw XLSX files, DuckDB database and upstream ingestion code are **not included in this public snapshot**. The dashboard is descriptive and **not** a complete charger register, real-time service or demand/sufficiency assessment.
