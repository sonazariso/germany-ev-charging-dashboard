# Germany EV Charging Analytics — public web dashboard

[**Live site**](https://sonazariso.github.io/germany-ev-charging-dashboard/) · [**Portfolio documentation**](../README.md) · [**Release status**](../SNAPSHOT_STATUS.md)

This directory contains the published sanitized **React + TypeScript + Vite + ECharts** application for the Germany EV Charging Analytics portfolio. It consumes approved aggregate CSV exports through a deterministic local preparation script and renders a static interactive dashboard. The browser makes no direct requests to the original official source workbooks, the upstream DuckDB database or any real-time charging service.

## Implemented views

| Route | View |
| --- | --- |
| `#national` | National Summary |
| `#geographic` | Geographic View — state map and charging-only BBSR historical district detail |
| `#urban-rural` | Urban vs. Rural Charging Infrastructure |
| `#fleet-charging` | EV Fleet & Charging Regional Distribution |
| `#ev-adoption` | Regional EV Adoption Dynamics |
| `#operators` | Charging Operator Landscape (privacy-screened) |
| `#quality` | Data Quality & Methodology (unnumbered view) |

Six numbered reports and one unnumbered methodology view are implemented. Reports 06 and 08 are not implemented.

## Local run

```bash
npm ci
npm run check
npm run dev
```

Validate and build production artifacts:

```bash
npm run prepare:data
npm run check
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
npm run preview
```

The `check` command validates the deterministic CSV-to-JSON preparation, Report 04/05/07 contracts and TypeScript source. The preparation step reads the committed sanitized files under `../data/exports/dashboard/`, validates their manifest shapes/hashes, reference dates, expected states, duplicate keys, national/state and historical 400/401 BBSR reconciliation, operator privacy fields and map-feature membership, then writes `public/data/dashboard.json`.

## Design and data contracts

The dashboard uses a static local 16-state GeoJSON asset. Equipment and point-slot counts are separate source grains; power bands use each point's maximum declared power. KBA stock is registered stock (not sales); the fixed July KBA / September BNetzA comparison is explicitly non-contemporaneous and cannot establish infrastructure adequacy. Historical BBSR classification is **charging-only**. Individual or uncertain operator names are withheld in the public export. The frontend preserves exact values in tooltips, source dates and explanatory methodology notes.

Details: [source and model](../docs/02-data-sources-and-model.md), [KPI definitions](../docs/03-data-quality-and-kpis.md), [user guide](../docs/05-dashboard-guide.md), [source licenses](../ATTRIBUTION.md).

## GitHub Pages deployment

The manual workflow [`.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml) runs checks, builds with the correct repository base path, verifies the release artifact allow-list and deploys the static site. The expanded seven-view source commit `c949a46e931b017fb8024ab6329031c3c357da09` completed the GitHub Pages deployment workflow [43405845265](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/43405845265) successfully on 13 November 2026. This records CI deployment evidence, not a new independent browser QA session.

## Reproduction boundary

The code here reproduces **the published web presentation using approved aggregate exports**, not the entire official-XLSX-to-DuckDB processing pipeline. Original ingestion modules, the working DuckDB database, raw official workbooks and private project history are intentionally absent. See [reproducibility and deployment](../docs/06-reproducibility-and-deployment.md).
