# Public snapshot and release status

**Status as checked on 13 November 2026:** The GitHub Pages workflow completed **successfully** for the seven-view Batch 51 source commit. The earlier documents claiming that Batch 51 was *still pending publication* described a local pre-release state and are superseded by the GitHub Actions record below. No new source snapshots or dashboard code changes are implied by this documentation revision.

**Operator correction status as checked on 8 December 2026:** The three
approved source-row-scoped display-name mappings are implemented and locally
validated and released. PR [#2](https://github.com/sonazariso/germany-ev-charging-dashboard/pull/2)
merged as `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c`; Pages workflow [run #4](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/48095735510)
succeeded in 38 seconds. Browser screenshots confirmed the three corrected
labels in the live Report 07 view. See the [operator backlog](docs/10-next-release-backlog.md).

## Current published source and deployment evidence

- Public repository: https://github.com/sonazariso/germany-ev-charging-dashboard
- GitHub Pages site: https://sonazariso.github.io/germany-ev-charging-dashboard/
- Published source commit: `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c`
- Completed GitHub Actions workflow: [Publish EV dashboard to GitHub Pages — run #4 / 48095735510](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/48095735510), created 2026-12-08, **conclusion: success**, duration 38 seconds
- Completed deployment steps: installation, deterministic source contract checks, production build, static artifact allow-list check, Pages artifact upload and `Deploy to Pages`
- Browser confirmation: screenshots verified the three corrected operator labels and their displayed measures in Report 07. Successful GitHub Pages deployment and browser evidence are recorded separately from local regression/build checks.

## Implemented routes in the deployed source

| Route | View | Status |
| --- | --- | --- |
| `#national` | National Summary | Implemented |
| `#geographic` | Geographic View with BBSR historical charging-only district drill-down | Implemented |
| `#urban-rural` | Urban vs. Rural Charging Infrastructure | Implemented |
| `#fleet-charging` | EV Fleet & Charging Regional Distribution | Implemented |
| `#ev-adoption` | Regional EV Adoption Dynamics | Implemented |
| `#operators` | Charging Operator Landscape (privacy-screened labels) | Implemented |
| `#quality` | Data Quality & Methodology (unnumbered) | Implemented |

Six numbered reports are implemented. Report numbers 06 and 08 are not included. The unnumbered methodology view is not a seventh numbered report.

## Historical publication states

| Date | Commit / workflow | Evidence |
| --- | --- | --- |
| 2026-11-05 | `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9` · [run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923) | Initial four-route GitHub Pages release was successful |
| 2026-11-11 | `c949a46e931b017fb8024ab6329031c3c357da09` | Batch 51 candidate source committed; older docs still said deployment pending |
| 2026-11-13 | [run 43405845265](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/43405845265) | The Batch 51 source was built and successfully deployed to GitHub Pages |
| 2026-12-08 | `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c` · [run #4 / 48095735510](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/48095735510) | PR #2 operator normalization correction merged and successfully deployed; browser screenshots verified the three corrected labels |

## Source snapshot values and quality contract

- BNetzA `2026-09-30`: **117,662 equipment**, **211,253 populated point slots**, **9,215.4173 declared equipment nominal MW**, 156,155 normal (≤22 kW) and 55,098 fast (>22 kW) slots; 40,950 ≥150 kW and 6,950 ≥350 kW slots.
- KBA FZ 27 stock dates: **2026-01-01**, **2026-04-01**, **2026-07-01**. The 16-state July BEV sum is **2,362,218**; the separate official national value is **2,365,047** including `Sonstige`.
- BBSR geography stand: **2025-12-31**; **400 historical target units** derived from **401 current BNetzA source geographic components**; settlement-type use is **charging-only**.
- Public operator extract: **7,139 rows**, **5,756 public label buckets**, with **12,867 equipment** and **19,936 point slots** withheld in the protective aggregated bucket.
- Source and derived-file hashes and licenses: [`ATTRIBUTION.md`](ATTRIBUTION.md); CSV shapes/hashes: [`export_manifest.json`](data/exports/dashboard/export_manifest.json).

## Scope boundary

This repository is a curated public **dashboard snapshot** and documentation of the full analytical journey. It includes sanitized aggregate CSVs, static frontend data, UI and verification scripts. It intentionally does **not** include raw official workbooks, full DuckDB database, original Python/SQL ingestion modules, local paths, internal research files or original working history. Documentation of the upstream stages is not the same as providing executable upstream source code.

## Change-management note

This file records a **GitHub-verified** deployment result. The initial source had dated, pre-deployment candidate statements. It does not create new data, re-run the upstream analytics project, modify site content or dispatch a new deployment. A future dataset refresh or dashboard release should be separately reconciled and recorded with its own commit and workflow evidence.
