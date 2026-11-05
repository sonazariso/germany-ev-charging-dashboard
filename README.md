# Germany EV Charging Analytics

An interactive Data Analyst portfolio dashboard for descriptive analysis of
Germany's published public-charging infrastructure and registered electric
vehicle stock.

**Live dashboard:** [Open Germany EV Charging Analytics](https://sonazariso.github.io/germany-ev-charging-dashboard/)
  · **[Public repository](https://github.com/sonazariso/germany-ev-charging-dashboard)**

The public release is a sanitized 46-file snapshot. It contains the static
React/TypeScript dashboard source, validated derived extracts, a low-resolution
16-state map, source notices, and the GitHub Pages workflow. It is not the
complete private upstream analytics pipeline: raw workbooks, DuckDB objects,
internal reports, private reference material, and local development history
are intentionally outside this repository.

## Project objective

The dashboard makes official German statistics easier to explore while keeping
reference dates, aggregation grain, source limitations, and interpretation
boundaries visible. It addresses four practical questions:

1. What is the national scale of the published charging register, and how are
   point slots distributed across declared power bands and equipment status?
2. How do charging points, fast-point share, BEV penetration, and registered
   BEV distribution vary across Germany's 16 federal states?
3. How does charging technology composition differ across the four historical
   BBSR settlement-structural types?
4. How has national BEV and PHEV passenger-car stock changed across the
   available KBA observations, and how do state BEV and charging-point shares
   compare descriptively?

These are descriptive questions. The dashboard does not estimate demand,
utilization, reliability, adequacy, investment need, or causal relationships.

## Official data sources

| Source | Reference date / stand | Use in the dashboard | Terms and reference |
| --- | --- | --- | --- |
| Bundesnetzagentur (BNetzA), Ladesäulenregister | 2026-09-30 | Equipment, charging-point slots, declared power bands, status, and state aggregates | [Official register notice](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/E-Mobilitaet/Ladesaeulenkarte/start.html) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Kraftfahrt-Bundesamt (KBA), FZ 27 | 2026-07-01 | National BEV/PHEV history and 16-state passenger-car stock comparison | [GovData FZ 27 record](https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu) · [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0) |
| Bundesinstitut für Bau-, Stadt- und Raumforschung (BBSR), `Raumgliederungen-Referenzen-2025` | Geographic stand 2025-12-31 | Historical four-category, charging-only comparison | [BBSR reference page](https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/download-referenzen.html) · [official workbook](https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/raumgliederungen-referenzen-2025.xlsx?__blob=publicationFile&v=3) · [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0) |
| DeutschlandGeoJSON / GIS-DATA (DIVA-GIS) | Current low-resolution source geometry | 16-state visualization only; metrics are not calculated from geometry | [Source repository](https://github.com/isellsoap/deutschlandGeoJSON) · [Unlicense](https://github.com/isellsoap/deutschlandGeoJSON/blob/main/LICENSE.md) |

The complete release notices, changed-data statements, local geometry credit,
and exact file hashes are in [`ATTRIBUTION.md`](ATTRIBUTION.md) and
[`web/public/data/geo-attribution.md`](web/public/data/geo-attribution.md).

## Data preparation and analytical approach

The public repository starts from sanitized, source-derived dashboard extracts
under [`data/exports/dashboard/`](data/exports/dashboard/). The private upstream
ingestion and DuckDB workflow is not included. The deterministic preparation
script [`web/scripts/prepare-data.mjs`](web/scripts/prepare-data.mjs):

- reads the CSV/JSON extracts and preserves source dates and source-file hashes;
- validates field types, dates, expected dimensions, state membership, and the
  four BBSR categories;
- derives fast-point shares and mutually exclusive declared-power bands from
  the approved extracts;
- combines the public runtime model into
  [`web/public/data/dashboard.json`](web/public/data/dashboard.json); and
- loads the local GeoJSON as a separate visualization asset without using an
  external map API.

The analytical grain is kept explicit. Equipment records and charging-point
slots are separate measures. Power bands are based on the maximum parsed
declared power per point slot:

- Normal: `≤22 kW`
- Fast: `>22 and <150 kW`
- High power: `≥150 and <350 kW`
- Ultra-fast: `≥350 kW`

The state comparison covers the 16 federal states. It compares each state's
share of the 16-state BEV stock with its share of the 16-state charging-point
total; the displayed percentage-point difference is a composition measure, not
a supply-gap or adequacy metric. The BBSR view is a historical charging-only
classification and does not join vehicle stock to BBSR types.

Validation controls include national and state reconciliation, mutually
exclusive power-band totals, 33 unique KBA history observations, 400
historical BBSR target units from 401 source components, 16 unique map
features, and share totals that reconcile to 100%. The sanitized export
manifest records the public CSV shapes, hashes, and validation status in
[`data/exports/dashboard/export_manifest.json`](data/exports/dashboard/export_manifest.json).

## Interactive report views

- [National Summary](https://sonazariso.github.io/germany-ev-charging-dashboard/#national)
  — headline equipment, point-slot, fast-point, BEV-stock, and nominal-power
  measures; power-band mix and distribution; equipment status; and a 33-point
  national BEV/PHEV history. Power-band segments and bars can be highlighted.
- [Geographic View](https://sonazariso.github.io/germany-ev-charging-dashboard/#geographic)
  — a local 16-state map, charging-point ranking, fast-point share, BEV
  penetration, and state selection/highlighting.
- [Urban vs. Rural Charging Infrastructure](https://sonazariso.github.io/germany-ev-charging-dashboard/#urban-rural)
  — absolute point-slot totals, linked 100% technology-mix comparison, and a
  table for the four historical BBSR settlement-structural types.
- [EV Fleet & Charging Regional Distribution](https://sonazariso.github.io/germany-ev-charging-dashboard/#fleet-charging)
  — 16-state BEV stock and charging distributions, share difference in
  percentage points, a context-only BEVs-per-point ratio, and a sortable linked
  table.

All navigation is hash-based, so the four views work from a static GitHub Pages
site without server-side routing.

## Technologies

- React `19.1.1` and React DOM `19.1.1`
- TypeScript `5.9.3`
- Vite `7.3.7`
- Apache ECharts `5.6.0`
- Lucide React `0.468.0`
- Node.js 22 / npm with the committed `web/package-lock.json`
- GitHub Actions and GitHub Pages for the manual static deployment

`echarts@5.6.0` remains under the accepted, time-limited risk boundary through
2026-12-04. No dependency update is part of this documentation follow-up.

## Local setup and validation

```bash
git clone https://github.com/sonazariso/germany-ev-charging-dashboard.git
cd germany-ev-charging-dashboard/web
npm ci
npm run check
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
```

For local development, run `npm run dev` from `web/`. To preview the exact
GitHub Pages build after `npm run build`, run `npm run preview`; use the
repository-prefixed path `/germany-ev-charging-dashboard/` when the base path
is set. The manual workflow repeats `npm ci`, `npm run check`, the Pages-base
build, and a generated-artifact allow-list before deployment.

## Known limitations

- The BNetzA register is a published notification register, not a complete
  census of every publicly accessible charger. A point slot is not a connector
  count, and equipment status is a snapshot label rather than uptime.
- BNetzA infrastructure is dated 2026-09-30 while the latest KBA stock
  comparison is dated 2026-07-01. Cross-source comparisons are therefore not
  contemporaneous.
- The 16-state comparison excludes the national `Sonstige` BEV subtotal; its
  denominators must not be combined with the 16-state totals.
- The 401 BNetzA source combinations map to 400 distinct KBA codes. Trier city
  and Trier-Saarburg share KBA code `07211`; its stock is joined once and is
  never allocated between the two source rows. The operational crosswalk has
  documented provisional qualifications and is not an official boundary
  gazetteer.
- BBSR uses the 2025-12-31 geographic stand and is applied here only as a
  historical charging classification. The harmonized Hanau/Main-Kinzig
  treatment does not claim an official 2026 Hanau classification, and no
  KBA-to-BBSR vehicle-stock join is used.
- The data do not support utilization, energy delivered, sessions, queue times,
  reliability, shortage/surplus, adequacy, investment need, or causality. Map
  geometry is for visual recognition only.

## License and attribution

Project code and documentation are provided under the included
[MIT License](LICENSE). Official datasets, derived extracts, map geometry, and
branding retain separate source and reuse terms; see
[`ATTRIBUTION.md`](ATTRIBUTION.md) for the required notices and links.

The owner declared that the four included runtime branding files were
generated with ChatGPT for this project. A separate pre-existing Adobe
publish-kit record provides export/publish-kit provenance and byte identity;
it is not treated as a substitute for a missing generation history. The exact
file hashes are preserved in `ATTRIBUTION.md`. The 34 audited screenshots and
the unused `icon-192.png`, `icon-512.png`, and `icon-1024.png` are excluded;
no additional screenshots or assets are part of this release.
