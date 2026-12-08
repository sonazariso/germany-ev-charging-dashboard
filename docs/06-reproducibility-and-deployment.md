# 06 — Reproducibility, public boundary and deployment

[← Dashboard guide](05-dashboard-guide.md) · [Next: development journey →](07-development-journey.md)

## Two distinct reproduction levels

| Level | What is supported? | Is it shipped here? |
| --- | --- | --- |
| **Public frontend** | Rebuild validation, JSON preparation, React/TypeScript/Vite asset generation from committed sanitized CSVs; run locally | **Yes** |
| **Original upstream analytics** | Download official workbooks, profile every worksheet, ingest DuckDB `raw`/`core`, create geographic reference layers and rederive the CSV extracts | **No** — this implementation and original raw files remain outside this public snapshot |

This distinction is intentional. The repository offers **end-to-end project documentation**, **not** a false claim of complete raw-data-to-dashboard code reproduction from this one download.

## Public directory layout

```text
README.md                      Portfolio entry point
ATTRIBUTION.md                 Official dataset/map/branding terms and hashes
SNAPSHOT_STATUS.md             Verified deployment and source snapshot state
docs/                          Project narrative, methodology, findings, guides
web/
  src/                         React pages, ECharts components, TypeScript types
  scripts/                     Deterministic CSV → JSON preparation and contract checks
  public/data/dashboard.json   Browser aggregate data
  public/data/germany-states.geo.json
  public/branding/             Approved runtime branding files
  package.json                 Frontend scripts and pinned dependencies
data/exports/dashboard/        Sanitized CSV contracts + export_manifest.json
scripts/22_prepare_operator_export.py
scripts/test_operator_normalization_candidate.py
.github/workflows/deploy-pages.yml  Manually initiated Pages build/deploy
```

## Build and run locally

Prerequisites: Node.js version **22** (matching the deployment workflow), npm and a working local checkout.

```bash
cd web
npm ci
npm run check
npm run dev
```

`npm run check` performs the repository's `prepare:data` step, Report 04/05/07 contract checks and TypeScript `--noEmit` validation. To build the same relative site structure used by GitHub Pages:

```bash
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
npm run preview
```

`prepare:data` validates the committed CSV and manifest expectations and writes `web/public/data/dashboard.json`. Its output is a static publishing artifact, not a refreshed BNetzA/KBA/BBSR dataset. Do not substitute source files or remove source notices without revalidating and reviewing their terms.

## Reproducing the original **analytical approach** (not an executable package)

The original analytics workflow was a macOS-local Python/SQL/DuckDB implementation. Its high-level stages were:

1. Record source locations, reference dates and workbook hashes in a versioned inventory.
2. Profile official XLSX files: worksheets, headers, widths, nulls and geographic keys.
3. Load original records with lineage into DuckDB `raw`, then normalize equipment, point-slot and KBA stock representations into `core`.
4. Validate entity/point totals, key uniqueness, power extraction and official stock subtotals.
5. Prepare a reference crosswalk to KBA registration regions; keep 24 provisional mappings, aggregate before the Trier shared-region join, and distinguish administrative systems.
6. Prepare the independent historical BBSR 2025 charging-only target layer (400 targets from 401 BNetzA components) without inventing a BBSR/KBA stock bridge.
7. Analyze geographic patterns, KBA stock/penetration, temporal sensitivity, evidence readiness and KPI publication statuses.
8. Generate date-labelled aggregate CSV exports with deterministic row-count and SHA-256 contracts. Publish only approved, privacy-safe aggregates to the web application.

The original working project has scripts and supporting reports for these stages, but they are **not vendored** in this repository. Do not present the above narrative as runnable shell commands or as an externally reproducible official-source ingest.

## Public data provenance and file identity

[`data/exports/dashboard/export_manifest.json`](../data/exports/dashboard/export_manifest.json) lists committed dashboard contracts and SHA-256 checksums. [`ATTRIBUTION.md`](../ATTRIBUTION.md) lists the source terms and current public export file identities. Each report must retain its actual reference dates: BNetzA **2026-09-30**, KBA **2026-01-01/04-01/07-01**, and historical BBSR geography **2025-12-31**.

Raw official XLSX files, DuckDB/WAL files, internal project reports, original source-ingestion modules, personal machine paths and direct equipment/point identifying data are outside the public snapshot. This boundary also reduces download size and avoids publishing privacy-sensitive operational records.

## Deployment evidence and process

GitHub Actions workflow: [`.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml). The deployment is **manual** (`workflow_dispatch`). The runner installs pinned app dependencies, runs the public checks, builds with `/germany-ev-charging-dashboard/`, verifies an allow-list of distribution files, uploads the Pages artifact and deploys.

- **Initial public baseline:** four routes, commit `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9`, [successful run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923) on 5 November 2026.
- **Expanded seven-view release:** commit `c949a46e931b017fb8024ab6329031c3c357da09`, [successful run 43405845265](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/43405845265) on 13 November 2026. This confirms the CI deployment result, not an independent manual browsing or UX/accessibility audit.
- **Operator-normalization release:** PR #2 merged as `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c`, [successful workflow #4 / run 48095735510](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/48095735510) on 8 December 2026. The run completed in 38 seconds, and browser screenshots verified the three corrected Report 07 labels and their measures.

The Pages workflow is not triggered automatically by a documentation-only commit; a new deployment requires a new manual dispatch if website assets have changed. Document-only updates can be committed without modifying the already deployed application.

## Safe future refresh checklist

For any future new source snapshot, verify source licenses, preserve old fingerprints and dates, reprofile and model upstream, rerun all upstream quality gates, regenerate privacy-safe CSVs, update the manifest, verify all public frontend contracts and totals, check the report labels/limitations, then publish through the manual workflow. A successful frontend build **cannot substitute for** upstream source validation.
