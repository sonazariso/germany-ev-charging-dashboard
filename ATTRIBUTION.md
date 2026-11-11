# Attribution and license notices

## Release-state distinction

The public repository and Pages site linked below are the earlier verified
four-route baseline. This local repository is the Batch 51 sanitized release
candidate prepared from the approved local implementation. The six numbered
reports, Data Quality & Methodology view, and district drill-down in this
candidate have not been pushed or deployed by Batch 51.

- Repository baseline: [sonazariso/germany-ev-charging-dashboard](https://github.com/sonazariso/germany-ev-charging-dashboard)
- Dashboard baseline: [sonazariso.github.io/germany-ev-charging-dashboard](https://sonazariso.github.io/germany-ev-charging-dashboard/)
- Baseline commit: `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9`
- Baseline workflow evidence: [GitHub Actions run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923)

This candidate is an independent sanitized snapshot, not the complete private
analytics project. Raw workbooks, DuckDB objects, internal reports, private
reference material, source-ingestion modules, machine-local paths, and the
original development history are excluded.

## Project code and documentation

Project code and documentation are provided under the included
[MIT License](LICENSE). MIT applies to project-authored code and documentation;
it does not expand the reuse rights of official datasets, derived data, map
geometry, or branding.

## Branding: generation, export evidence, file identity, and terms

These are separate records:

- The owner declared that the four runtime branding images were generated with
  ChatGPT by the owner for this project. This is owner-provided provenance and
  project-use authorization for the exact files listed below.
- A separate pre-existing owner-supplied publish-kit record identifies Adobe
  export/publish-kit evidence and proves byte identity with the included files.
  It does not reconstruct a missing generation history.
- No exact product configuration, account, generation date, prompt, session
  record, or embedded generation metadata was found; none is invented here.

The four approved runtime files are preserved byte-for-byte:

| File | Use | SHA-256 |
| --- | --- | --- |
| `web/public/branding/favicon.ico` | Browser favicon | `1a84102c8e2676a6919f2551df8c1393fc715aa57f17d0ffe8698c32614784eb` |
| `web/public/branding/icon-32.png` | Browser icon | `80a64e63fbf5122f1ce426f0a14de818f5e6ee61f024abf9292e316c50389735` |
| `web/public/branding/icon-64.png` | Header mark | `7a180ffeb04cbab9212a20d8fec6061fde66f26f1dce5e270f636246561a17bf` |
| `web/public/branding/icon-180.png` | Apple touch icon | `63a0dd3e2d104a9762acb9b285eddf2ab3d443db44732f329d695b77315008eb` |

The [Adobe General Terms](https://www.adobe.com/legal/terms.html) and [Adobe
Generative AI user guidelines](https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html)
are service-level references only. No apparent third-party logo, mark,
watermark, or embedded text was found in the four files. The branding is not
silently relicensed under MIT, and this notice is not a legal opinion about
exclusive copyright in every jurisdiction.

## BNetzA charging-register data

Charging-register values are derived from the Bundesnetzagentur
(`bundesnetzagentur.de`) Ladesäulenregister snapshot dated `2026-09-30`. The
[official charging-station map and download notice](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/E-Mobilitaet/Ladesaeulenkarte/start.html)
describes download, sharing, reproduction, and editing under CC BY 4.0 with
attribution.

> Source: Bundesnetzagentur, Ladesäulenregister, reference date 2026-09-30,
> bundesnetzagentur.de; Creative Commons Attribution 4.0 International (CC BY
> 4.0), https://creativecommons.org/licenses/by/4.0/. Candidate files are
> changed/aggregated dashboard extracts.

## KBA vehicle-stock data

Vehicle-stock values use KBA FZ 27 context dated `2026-01-01`, `2026-04-01`,
and `2026-07-01`. The source is identified in the [GovData KBA FZ 27
record](https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu)
and reviewed against [Datenlizenz Deutschland – Namensnennung
2.0](https://www.govdata.de/dl-de/by-2-0). Dashboard values are
derived/combined extracts, not an unmodified source publication.

> Source: Kraftfahrt-Bundesamt (KBA), FZ 27 — Bestand an Kraftfahrzeugen und
> Kraftfahrzeuganhängern nach ausgewählten Merkmalen; reference dates
> 2026-01-01, 2026-04-01, and 2026-07-01; Datenlizenz Deutschland –
> Namensnennung – Version 2.0 (dl-de/by-2-0), https://www.govdata.de/dl-de/by-2-0;
> dataset URI: https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu.
> Data are changed/processed extracts.

## BBSR historical geography

The urban/rural comparison and district drill-down use the BBSR reference
tables at geographic stand `2025-12-31`. The [BBSR reference
page](https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/download-referenzen.html)
and the official workbook usage notes provide the source and license context.

> Source: Bundesinstitut für Bau-, Stadt- und Raumforschung: Laufende
> Raumbeobachtung des BBSR; geographic stand 2025-12-31; Datenlizenz
> Deutschland – Namensnennung – Version 2.0 (dl-de/by-2-0),
> https://www.govdata.de/dl-de/by-2-0; reference page:
> https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/download-referenzen.html.
> Data are changed/processed into a four-category historical charging
> reference and combined with BNetzA charging aggregates.

## State-map geometry

The local 16-state, low-resolution geometry comes from
[DeutschlandGeoJSON](https://github.com/isellsoap/deutschlandGeoJSON), with
GIS-DATA / DIVA-GIS credit. The source repository identifies the geometry
under the [Unlicense](https://github.com/isellsoap/deutschlandGeoJSON/blob/main/LICENSE.md).
The exact source path, access date, coverage, coordinate system, and local
hash are recorded in
[`web/public/data/geo-attribution.md`](web/public/data/geo-attribution.md).

> Source: DeutschlandGeoJSON, `2_bundeslaender/4_niedrig.geo.json`; GIS-DATA /
> DIVA-GIS credit retained; source license: Unlicense. The local asset is used
> only for 16-state visualization; its SHA-256 is recorded in the local notice.

## Operator privacy boundary

The operator extract is an aggregate, privacy-screened transformation of the
published BNetzA register. The internal source label is not treated as a
unique legal entity. Before public generation, labels with personal, family,
sole-trader, compound, civil-law-partnership, title, or other uncertain cues
are mapped to the fixed public bucket `Withheld individual operators`.

The candidate publishes only the approved public label/bucket, privacy status,
state, source date, and aggregate equipment/point/power counts. It contains no
equipment IDs, source IDs, Excel row numbers, raw point keys, display names,
addresses, coordinates, EVSE IDs, Public Keys, or identifiable individual
operator names. The public extract reconciles 117,662 equipment records and
211,253 point slots, including 12,867 equipment and 19,936 point slots in the
withheld bucket.

## Exact public data inventory

The following files are changed, aggregated, or combined dashboard outputs,
except for the copied map geometry and notices. Hashes make the candidate
inventory reproducible.

| File | Shape / role | SHA-256 |
| --- | ---: | --- |
| `data/exports/dashboard/national_charging_2026_09_30.csv` | 1 × 14 | `df9cd80325ec8faa7829aeb46ad3a755ff50d60c5872d97842a517af7508bf41` |
| `data/exports/dashboard/state_charging_2026_09_30.csv` | 16 × 15 | `df36137c44e61b0da8fb9c20e80ff6ce59abb6d2cd0891e5da9ed6daefd202e5` |
| `data/exports/dashboard/bbsr_district_charging_2025_geography.csv` | 400 × 27 | `ae1f80513f071afdde2ac1fc3b885881cef296a22180769ecd09a62eb66288bc` |
| `data/exports/dashboard/bbsr_type_charging_2025_geography.csv` | 4 × 23 | `0f61f86cccbeb254027b8aed7ae5a29ad12a64d8cc91b6be7ee843d32d54b589` |
| `data/exports/dashboard/kba_state_ev_stock_2026.csv` | 48 × 13 | `d41bf606ff2aaeb82580555879a009d9aca0bab70167afe6db526e299609122b` |
| `data/exports/dashboard/state_ev_charging_comparison_2026.csv` | 16 × 28 | `8c2102cc3f32221f06f8f21eebe93039a4b42070cf65eda6f18e35187f9b9d62` |
| `data/exports/dashboard/kba_national_stock_history.csv` | 33 × 10 | `48bc403b70954366eec1977a7e3c025b54cf69b601cd0902e4630978ff0dd024` |
| `data/exports/dashboard/operator_charging_2026_09_30.csv` | 7,139 × 8 | `5d3e790445bd708d2e24f8dce2aefb0f90a72dda5a6a0c807f1f5695996ef693` |
| `data/exports/dashboard/preparation/power_band_distribution_2026_09_30.csv` | 4 × 5 | `95df11bca202a77ff4fc0928f6d2588c5f5bf821837ae976a7fb75d9a437016` |
| `data/exports/dashboard/preparation/equipment_status_breakdown_2026_09_30.csv` | 2 × 5 | `35c58ab18e1c7e1e04c3893bf22f75633f26a6b186f48c9deb589f29eae1a0ff` |
| `data/exports/dashboard/export_manifest.json` | sanitized manifest | `f6fdf422522acb7a84a348881098eef585c15de09ce039610dfc6e281307118a` |
| `web/public/data/dashboard.json` | runtime aggregate | `c971e5177a898120abfaed996295be1c69fcf1e481353526b9fceba7e93d6528` |
| `web/public/data/germany-states.geo.json` | 16 features | `9d5f5b14b48e262d2ce916cf7ab249f1342196e4dd0fde55a0af6132f995a54f` |
| `web/public/data/geo-attribution.md` | geometry notice | `ff27c4fc0fd13fd48e06671ec08bb3d9fe7afdaf7ce8c8e192a324b33495a614` |

## Excluded assets and publication controls

Only the four direct runtime branding files listed above are included. All 34
audited visual-QA screenshots and the unused `icon-192.png`, `icon-512.png`,
and `icon-1024.png` files are excluded. The workflow rejects those unused icon
sizes and unexpected production artifacts. No raw workbook, DuckDB database or
WAL, secret, private reference, internal report, source-preparation module,
machine-local path, or generated `dist/` directory is part of the candidate.
