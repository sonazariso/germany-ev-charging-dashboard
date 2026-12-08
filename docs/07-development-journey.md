# 07 — Development journey, decisions and delivery milestones

[← Reproduction & deployment](06-reproducibility-and-deployment.md) · [Next: portfolio case study →](08-portfolio-case-study.md)

This is a **summary of evidenced project stages**, not a copy of the private/local Git history. Earlier batches ran in the original analytical project; the sanitized public repository preserves the approved dashboard deliverable and representative outputs. Dates identify recorded release/analysis milestones rather than exact start/finish dates for every batch.

| Phase / batch | Work performed | Key decision or outcome |
| --- | --- | --- |
| **Initial foundation / Phases 01–03** | Download/profile BNetzA and KBA spreadsheets, inspect source worksheets, build DuckDB `raw`/`core`, run source-aware validation | Preserve full source detail; separate equipment and point grains |
| **Batches 01–04** | Baseline audit, power/geography feasibility, crosswalk draft, reusable read-only batch runner, project documentation and local Git governance | Document lineage and avoid unapproved changes |
| **Batches 05–08** | 401-to-400 KBA registration-region matching, backup-guarded geographic-layer deployment and independent source-code/boundary review | Aggregate before stock join; retain 24 provisional mappings; do not split Trier stock |
| **Batches 09–12** | BBSR source/reference acquisition, 2025 typology build, source-aware BBSR/KBA compatibility investigations | Do not fabricate a direct BBSR-to-KBA registration-region bridge |
| **Batches 13, 13.1, 13.2** | Charging-only BBSR layer, separately labelled owner scenario, historical target reconstruction with Hanau/Main-Kinzig and Kassel safeguards | Use 400 historical targets from 401 current source components, retain distinctions |
| **Batches 14–17** | Charging composition and concentration, 2026 KBA BEV/PHEV stock and ownership studies, fixed state EV/charging comparisons, retrospective commissioning-date sensitivity | Separate descriptive findings from unsupported adequacy or historical claims |
| **Batch 18** | Analytics readiness and evidence-gated KPI catalog | 59 candidate KPIs: 16 headline, 11 date-qualified, 8 context, 17 exploratory, 7 unsupported |
| **Batch 19** | Versioned deterministic dashboard/BI CSV export contracts | Validated extracts at explicit grains, manifest hashes |
| **Batches 20–22** | Tableau semantic design and two-page presentation preparation; Desktop authoring/automation feasibility investigations | Tableau workbook was **not** delivered; pivot to a reproducible web frontend |
| **Batch 23** | React/TypeScript/Vite/ECharts two-view local implementation | `#national` and `#geographic` validated locally |
| **Batches 24–51** | Progressive responsive visual improvements, additional reports, quality/methodology appendix, privacy-screened operator view and release checks | Final public source contains six numbered reports plus unnumbered quality view; no Reports 06/08 |
| **5 Nov 2026** | Initial independent sanitized public GitHub Pages publication | Four live routes and verified deploy run `42016860923` |
| **13 Nov 2026** | Latest Pages build/deploy based on Batch 51 source | Seven-view source commit `c949a46e`, verified successful workflow `43405845265` |
| **8 Dec 2026** | Approved operator display-name correction merged and deployed | PR #2, merge commit `f86b0cf4`, successful Pages workflow #4 in 38 seconds; browser screenshots verified Report 07 labels and measures |

## Important architecture decisions and trade-offs

**Python/DuckDB for analytics** kept complete source detail, enabled reproducible SQL-based profiling and aggregation and avoided silently collapsing granularity. **Aggregate extracts for the browser** removed the need for runtime database access and minimized shipped data. **Separate source domains** were chosen rather than forcing one universal star schema across mismatched dates and geographic identifiers. Tableau was investigated and partially prepared but a finished Tableau workbook was never published; the browser dashboard became the concrete output.

**Geographic conservatism** was a deliberate analytical choice: the 24 operational crosswalk mappings retained provisional flags; Trier stock was not duplicated; the BBSR urban/rural analysis remained charging-only; source vintage differences were visible. These are quality decisions, not unfinished numerical reconciliations to hide.

**Privacy and publication:** the public version excludes original workbooks, personal operator names, raw point/equipment identifiers, local files and the working database. Operator aggregates retain national totals through a fixed withheld bucket. This is a documented sanitized snapshot rather than a full mirror of the development project.

## Validation milestones

The analytical baseline reconciles **117,662** equipment to **211,253** point slots; equipment declared points equal populated slots, and the four exclusive power bands sum exactly. The 400-region KBA stock model preserves one BEV observation per registration region/date; the BBSR historical reconstruction preserves all charging totals. Public data preparation validates manifest hashes, row and column contracts, source dates, geometry membership and operator privacy rules. The final Pages workflow completed successfully for the source commit specified above.

## Status at publication

**Delivered:** source-aware, end-to-end documented analytics story plus a seven-view interactive, deployed public dashboard. **Not delivered in this repo:** runnable upstream DuckDB/source-ingestion project, a native Tableau workbook, a full public charger census or real-time charging analytics.

The project is a portfolio demonstration of modeling discipline, validation and communication, not a production nationwide charging observability service.
