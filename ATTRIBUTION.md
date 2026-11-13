# Attribution, licenses, provenance and public-export inventory

## Public-release boundary and current status

This repository contains the **approved, sanitized dashboard snapshot** and an end-to-end *documentation* case study. It is **not** a mirror of the original analytical working project: raw source workbooks, DuckDB files, private reference material, internal reports, source-ingestion modules and original working Git history are not shipped here.

The initial four-route public release was built at commit `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9` ([successful run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923)). The expanded Batch 51 source is commit `c949a46e931b017fb8024ab6329031c3c357da09`; [run 43405845265](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/43405845265) **successfully built and deployed it on 13 November 2026**. Older draft statements that this source was awaiting initial push no longer apply. See [release status](SNAPSHOT_STATUS.md).

## Scope of project license

The repository includes [LICENSE](LICENSE) for project-authored code and documentation. This **does not** automatically relicense the official source datasets, changed/derived data, imported map geometry or the included branding. Each of those materials keeps its own provenance, terms and attribution obligations. Licenses and attribution statements below must remain with redistributed outputs.

## BNetzA — published charging register

- **Publisher:** Bundesnetzagentur.
- **Dataset:** *Ladesäulenregister* (published charging equipment register), snapshot **2026-09-30**.
- **Official page:** https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/E-Mobilitaet/Ladesaeulenkarte/start.html
- **License context:** Creative Commons Attribution 4.0 International, https://creativecommons.org/licenses/by/4.0/.
- **Transformation disclosure:** Public dashboard counts are *changed and aggregated* derivatives, not an unmodified copy of the original XLSX.

> Source: Bundesnetzagentur, Ladesäulenregister, data stand 2026-09-30, bundesnetzagentur.de; CC BY 4.0. Data transformed and aggregated for this independent project.

The register does **not** claim exhaustive coverage of every public charging station. Equipment, populated point slots, declared maximum point power and declared equipment nominal power are different analytical measures.

## KBA — FZ 27 vehicle stock

- **Publisher:** Kraftfahrt-Bundesamt (KBA).
- **Dataset:** *FZ 27 — Bestand an Kraftfahrzeugen und Kraftfahrzeuganhängern nach ausgewählten Merkmalen*.
- **Reference dates:** **2026-01-01, 2026-04-01, 2026-07-01**.
- **GovData source:** https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu
- **License context:** Datenlizenz Deutschland – Namensnennung – Version 2.0 (`dl-de/by-2-0`): https://www.govdata.de/dl-de/by-2-0.
- **Transformation disclosure:** KBA dashboard data are date-labelled, selected, combined and aggregated stock extracts, not a source-accurate recreation of the original workbooks.

> Source: Kraftfahrt-Bundesamt, FZ 27, reference dates 2026-01-01/04-01/07-01, Datenlizenz Deutschland – Namensnennung – Version 2.0; data transformed for the dashboard.

## BBSR — historical 2025 administrative settlement classification

- **Publisher:** Bundesinstitut für Bau-, Stadt- und Raumforschung (BBSR).
- **Reference:** *Laufende Raumbeobachtung* / Raumgliederungen references; **2025-12-31 geographic stand**.
- **Official reference:** https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/download-referenzen.html
- **License context:** Datenlizenz Deutschland – Namensnennung – Version 2.0: https://www.govdata.de/dl-de/by-2-0.
- **Transformation disclosure:** The four-category historical target-unit mapping was produced as a **charging-only** geographic reference and combined with BNetzA September 2026 aggregate charging metrics. It is not an official 2026 boundary reclassification, a KBA bridge or a BBSR-type-specific EV stock calculation.

> Source: Bundesinstitut für Bau-, Stadt- und Raumforschung, Laufende Raumbeobachtung des BBSR, geographic stand 2025-12-31, dl-de/by-2-0; historical target geography and charging metrics transformed for this project.

## Local state map geometry

- **Source:** [DeutschlandGeoJSON](https://github.com/isellsoap/deutschlandGeoJSON), `2_bundeslaender/4_niedrig.geo.json`; underlying GIS-DATA / DIVA-GIS attribution retained.
- **Source license:** [Unlicense](https://github.com/isellsoap/deutschlandGeoJSON/blob/main/LICENSE.md).
- **Use:** display of 16 German federal-state polygon features. The official infrastructure and vehicle counts are **not** inferred from map area or geometry.
- **Local provenance:** [geo-attribution.md](web/public/data/geo-attribution.md), including source path, access details, coordinate system and asset checksum.

## Branding provenance and restrictions

The owner reported that the four included runtime branding images were generated with ChatGPT for this project. A separate, pre-existing owner-provided publish-kit record gives Adobe export evidence and byte matches for the approved runtime files. These are distinct kinds of provenance; no lost prompt, session record, account configuration or exact generation history is reconstructed.

The file identity and approved uses are:

| Runtime file | Use | SHA-256 |
| --- | --- | --- |
| `web/public/branding/favicon.ico` | Browser favicon | `1a84102c8e2676a6919f2551df8c1393fc715aa57f17d0ffe8698c32614784eb` |
| `web/public/branding/icon-32.png` | Browser icon | `80a64e63fbf5122f1ce426f0a14de818f5e6ee61f024abf9292e316c50389735` |
| `web/public/branding/icon-64.png` | Header mark | `7a180ffeb04cbab9212a20d8fec6061fde66f26f1dce5e270f636246561a17bf` |
| `web/public/branding/icon-180.png` | Apple touch icon | `63a0dd3e2d104a9762acb9b285eddf2ab3d443db44732f329d695b77315008eb` |

The [Adobe General Terms](https://www.adobe.com/legal/terms.html) and [Adobe generative AI user guidelines](https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html) are provided as service-level references; they do not prove a missing generation history. The branding is **not** silently relicensed under MIT, and this notice is not a legal opinion regarding exclusive rights in any jurisdiction. Unused branding sizes and archived visual QA screenshots are excluded from the production artifact.

## Operator privacy and aggregation

The source operator name/label is not treated as a uniquely verified legal entity. Personal, family, sole-trader, compound, civil-law-partnership, title-bearing or uncertain source labels are conservatively assigned to `Withheld individual operators` before public export. Only safe public labels/buckets, state, source date and aggregated counts are published. The operator export reconciles the full **117,662 equipment** and **211,253 point slots**, with **12,867 equipment** and **19,936 slots** assigned to the withheld bucket.

No raw operator personal names, equipment IDs, equipment addresses, source point keys, EVSE IDs, Public Keys, display names or coordinates are included in the public operator extract. Visible source operator labels are not asserted to represent distinct legal entities.

## Exact public aggregate file inventory

The following files are the committed approved changed/aggregated public dashboard outputs. Their checksums were recorded against the Batch 51 data snapshot; they are **not** a hash of the original raw source workbooks. The low-resolution GeoJSON is a separately sourced map asset.

| Public path | Validated shape | SHA-256 |
| --- | --- | --- |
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
| `data/exports/dashboard/export_manifest.json` | Public manifest | `f6fdf422522acb7a84a348881098eef585c15de09ce039610dfc6e281307118a` |
| `web/public/data/dashboard.json` | Runtime aggregate | `c971e5177a898120abfaed996295be1c69fcf1e481353526b9fceba7e93d6528` |
| `web/public/data/germany-states.geo.json` | 16 features | `9d5f5b14b48e262d2ce916cf7ab249f1342196e4dd0fde55a0af6132f995a54f` |
| `web/public/data/geo-attribution.md` | Geometry notice | `ff27c4fc0fd13fd48e06671ec08bb3d9fe7afdaf7ce8c8e192a324b33495a614` |

Detailed CSV row/column/hash expectations appear in [export_manifest.json](data/exports/dashboard/export_manifest.json). Any future source update requires rechecking the files and refreshing this inventory; these hashes apply only to the referenced existing public data release.

## Excluded assets and controls

No raw BNetzA/KBA/BBSR XLSX, DuckDB file/WAL, original Python/SQL ingestion module, unapproved geographic reference, secret, machine path, personal operator label, private material, archived visual-QA screenshot or generated `dist/` directory is intentionally part of this public snapshot. The GitHub Pages workflow verifies an allow-list of approved static site artifacts and prevents unexpected files from being deployed.
