# 02 — Official sources, grain, geographic design and lineage

[← Overview](01-project-overview.md) · [Next: data quality & KPIs →](03-data-quality-and-kpis.md)

## Official source inventory

| Data publisher | Material used | Relevant date(s) | Grain / role |
| --- | --- | --- | --- |
| **Bundesnetzagentur (BNetzA)** | *Ladesäulenregister* | 2026-09-30 | One published equipment record may contain multiple populated charging-point slots; infrastructure data |
| **Kraftfahrt-Bundesamt (KBA)** | *FZ 27* vehicle stock | 2026-01-01; 2026-04-01; 2026-07-01 | Registered passenger-car, BEV and PHEV stock, with national, state, registration-region and worksheet-specific reporting grains |
| **Bundesinstitut für Bau-, Stadt- und Raumforschung (BBSR)** | *Raumgliederungen-Referenzen*, 2025 | Geographic stand 2025-12-31 | Four-category settlement-structural classification of historical administrative districts |
| **DeutschlandGeoJSON / GIS-DATA (DIVA-GIS)** | Low-resolution state polygons | Geographic visualization | 16-state geometry; never a source for numeric KPIs |

Official source URLs, transformation attribution, licensing and checksums are maintained in [ATTRIBUTION.md](../ATTRIBUTION.md). The BNetzA published register is a notification register, **not an exhaustive census of public chargers**.

## The most important grain distinction

- **Charging equipment:** one BNetzA published equipment row; equipment count, equipment type/status, declared equipment nominal power, operator source label.
- **Charging-point slot:** an individual populated point field parsed from an equipment row; point count and maximum declared point power. A populated point is *not* necessarily one connector, one simultaneous charging session or real-time availability.
- **KBA registered stock:** passenger cars as of a specific stock reference date, not sales, newly registered cars or charging demand.
- **BBSR historical target unit:** a 2025 administrative district assigned exactly one of the four selected settlement types. This is a **charging-only** analysis when paired with the September 2026 BNetzA snapshot.

Never sum an equipment-level nominal-power value after a one-to-many point join. Aggregate equipment measures at equipment grain and point measures at point grain **before** combining to geographic or presentation totals.

## Analytical model in the upstream DuckDB project

The original local analytical pipeline used four logical schemas:

| Schema | Purpose | Example role |
| --- | --- | --- |
| `raw` | Preserve original data, worksheet lineage and fields | BNetzA rows, KBA source worksheet content |
| `core` | Normalize typed entities and stable analytical rows | Charging equipment, charging points, KBA vehicle-stock representations |
| `reference` | Hold governed mappings and their evidence/quality flags | BNetzA source geography to KBA registration region, BBSR bridge |
| `analytics` | Produce validated read-only analytical outputs | National/state infrastructure, KBA trends, dated comparisons, historical BBSR charging summaries |

The exact physical schema, creation scripts and DuckDB file are **not distributed** in this sanitized dashboard repository. This is a logical explanation of the completed upstream work, not a runnable DDL package.

### Relationship discipline

```mermaid
flowchart TB
    Equipment[Equipment — BNetzA source key] -->|one to many| Point[Populated charging-point slots]
    Equipment --> EC[Equipment-level aggregated totals]
    Point --> PC[Point-level aggregated totals]
    EC --> State[State and dated national contracts]
    PC --> State
    State --> Dash[Dashboard JSON]
    KBA[KBA stock by date / state / KBA region] --> Stock[Same-grain stock aggregates]
    Stock --> Comparison[Fixed July KBA vs September BNetzA state comparison]
    State --> Comparison
    BBSR[BBSR 2025 historical district mapping] --> BBSROut[Charging-only type and district contracts]
    Point --> BBSROut
```

The fixed state comparison is a *descriptive pairing*, not an official demand/supply relationship. There is **no validated BBSR-to-KBA bridge for category-specific vehicle-stock denominators**.

## Geographic reconciliation and known edge cases

- The BNetzA source exposes **401 geographic source components**; the KBA registration-region model contains **400 codes**. The governed crosswalk has 401 rows and 24 explicitly provisional operational mappings. A code mapping is not proof that all AGS/ARS/KBA administrative systems are interchangeable.
- **Trier:** distinct administrative components map to one shared KBA registration region (`07211`). The KBA stock is counted *once*, after grouping the infrastructure to KBA code. No unsupported city-versus-county allocation is performed.
- **Hanau / Main-Kinzig:** the September source has distinct components. The historical 2025 BBSR target geography is reconstructed as **400 target units from 401 current components**, preserving the historical Main-Kinzig relationship. A separate prior exploratory owner scenario is not represented as an official 2026 BBSR category.
- **Kassel:** the historical boundary reconstruction keeps city and county categories distinct and documents the corrected join.
- **`Sonstige`:** KBA's national record includes an official residual not attributed to a named state. Compare 16 states only with the 16-state infrastructure sum; do not allocate the residual to states or silently substitute the `Deutschland` total.

## Published, audited aggregate contracts

These are available under [`data/exports/dashboard/`](../data/exports/dashboard/) with row counts/hashes in [`export_manifest.json`](../data/exports/dashboard/export_manifest.json):

| CSV | Rows | Key / scope |
| --- | ---: | --- |
| `national_charging_2026_09_30.csv` | 1 | Germany × BNetzA snapshot |
| `state_charging_2026_09_30.csv` | 16 | State × BNetzA snapshot |
| `bbsr_district_charging_2025_geography.csv` | 400 | Historical BBSR district × BBSR vintage × BNetzA snapshot |
| `bbsr_type_charging_2025_geography.csv` | 4 | Historical BBSR type × BNetzA snapshot |
| `kba_state_ev_stock_2026.csv` | 48 | 16 states × 3 KBA stock dates |
| `state_ev_charging_comparison_2026.csv` | 16 | State × fixed 2026-07-01 KBA / 2026-09-30 BNetzA pair |
| `kba_national_stock_history.csv` | 33 | National time-series stock date |
| `operator_charging_2026_09_30.csv` | 7,139 | Privacy-safe operator label/bucket × state × snapshot |
| `preparation/power_band_distribution_2026_09_30.csv` | 4 | Mutually exclusive point-power bands |
| `preparation/equipment_status_breakdown_2026_09_30.csv` | 2 | Published equipment status |

The public operator dataset intentionally groups uncertain or individual labels into `Withheld individual operators`; it is **not a legal-entity-normalized operator registry**. The official workbooks, BNetzA equipment identifiers, addresses, coordinates, EVSE IDs, raw point keys and private working references are not published in the public dashboard data.

## End-to-end lineage versus what you can reproduce here

**Upstream analytics (documented, not included):** official workbook download → SHA-256 inventory → streaming profile → source-preserving `raw` → normalized `core` → governed reference joins → validated `analytics` queries → aggregate CSV exports.

**Public repository (included):** approved CSV exports and manifest → `web/scripts/prepare-data.mjs` validates schema, hashes and reconciliation → `web/public/data/dashboard.json` + 16-state GeoJSON → React/ECharts renders seven views → GitHub Actions builds and deploys the site.

The distinction protects personal information, source provenance, working history and analytic reproducibility claims.
