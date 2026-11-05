# Attribution and license notices

## Verified public release

This repository is the verified sanitized public release of Germany EV
Charging Analytics:

- Repository: [sonazariso/germany-ev-charging-dashboard](https://github.com/sonazariso/germany-ev-charging-dashboard)
- Dashboard: [sonazariso.github.io/germany-ev-charging-dashboard](https://sonazariso.github.io/germany-ev-charging-dashboard/)
- Release commit: `a04ce063b305e60d4b304efb02dc7fdaa7c84eb9`
- Successful deployment: [GitHub Actions run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923)

The release contains 46 sanitized source, extract, notice, and workflow files.
It contains no audited screenshots and no unused `icon-192.png`,
`icon-512.png`, or `icon-1024.png` files. The repository is a public dashboard
snapshot, not the complete private upstream analytics pipeline; raw workbooks,
DuckDB objects, internal reports, and private reference material are not part
of this release.

## Project code and documentation

Project code and documentation are provided under the included
[MIT License](LICENSE). The MIT license does not expand the reuse rights of
official datasets, derived data, map geometry, or branding.

## Branding: generation, export evidence, file identity, and terms

These are separate records and should not be conflated:

### Generation record

The owner declared that all branding images were generated with ChatGPT by the
owner for this project. This is the owner-provided provenance and project-use
authorization for the four exact runtime files listed below. No exact product
configuration, account, generation date, prompt, session record, or embedded
generation metadata was found in the available project evidence; none is
invented here.

### Export and editing evidence

The separate, pre-existing owner-supplied `germany-ev-dashboard-publish-kit.zip`
record identifies the supplied previews as Adobe-generated and proves byte
identity with the files included here. It is publish-kit/export evidence. It
does not establish that Adobe was the generation product for every file, and it
does not reconstruct a missing generation history.

### Exact file identity

The four runtime branding files are preserved byte-for-byte with these approved
SHA-256 values:

| File | Use | SHA-256 |
|---|---|---|
| `web/public/branding/favicon.ico` | Browser favicon | `1a84102c8e2676a6919f2551df8c1393fc715aa57f17d0ffe8698c32614784eb` |
| `web/public/branding/icon-32.png` | Browser icon | `80a64e63fbf5122f1ce426f0a14de818f5e6ee61f024abf9292e316c50389735` |
| `web/public/branding/icon-64.png` | Header mark | `7a180ffeb04cbab9212a20d8fec6061fde66f26f1dce5e270f636246561a17bf` |
| `web/public/branding/icon-180.png` | Apple touch icon | `63a0dd3e2d104a9762acb9b285eddf2ab3d443db44732f329d695b77315008eb` |

### Contractual terms

The [Adobe General Terms](https://www.adobe.com/legal/terms.html) and
[Adobe Generative AI user guidelines](https://www.adobe.com/legal/licenses-terms/adobe-gen-ai-user-guidelines.html)
are current service-level references. They describe ownership and the user’s
responsibility for third-party copyright, trademark, privacy, and publicity
rights; they are not a file-specific historical contract or generation record.
No apparent third-party logo, mark, watermark, or embedded text was found in
the four files. The branding is not silently relicensed under MIT and this
notice is not a legal opinion about exclusive copyright in every jurisdiction.

## BNetzA charging-register data

Charging-register values are derived from the German Federal Network Agency
(`Bundesnetzagentur`) snapshot dated 2026-09-30. The official [BNetzA charging
station map and download notice](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/E-Mobilitaet/Ladesaeulenkarte/start.html)
states that the register data may be downloaded, stored, shared, reproduced,
and edited under CC BY 4.0 with attribution to `bundesnetzagentur.de`.

Required release notice:

> Source: Bundesnetzagentur, Ladesäulenregister, reference date 2026-09-30,
> bundesnetzagentur.de; Creative Commons Attribution 4.0 International (CC BY
> 4.0), https://creativecommons.org/licenses/by/4.0/. The release files are
> changed/aggregated dashboard extracts.

## KBA vehicle-stock data

Vehicle-stock values use the KBA FZ 27 source context dated 2026-07-01. The
dataset is identified in the [GovData KBA FZ 27
record](https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu)
and is reviewed against [Datenlizenz Deutschland – Namensnennung 2.0](https://www.govdata.de/dl-de/by-2-0).
The dashboard values are derived/combined extracts, not an unmodified source
publication.

Required release notice:

> Source: Kraftfahrt-Bundesamt (KBA), FZ 27 — Bestand an Kraftfahrzeugen und
> Kraftfahrzeuganhängern nach ausgewählten Merkmalen, reference date
> 2026-07-01; Datenlizenz Deutschland – Namensnennung – Version 2.0
> (dl-de/by-2-0), https://www.govdata.de/dl-de/by-2-0; dataset URI:
> https://www.govdata.de/suche/daten/fz-27-2026-bestand-an-kraftfahrzeugen-und-kraftfahrzeuganhangern-nach-ausgewahlten-merkmalen-bu.
> Data changed/processed and, in the state comparison, combined with BNetzA
> data.

## BBSR historical geography

The urban/rural comparison uses the BBSR historical geography vintage dated
2025-12-31. The intended source reference is the [BBSR Raumbeobachtung
reference page](https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/download-referenzen.html).
The official workbook’s `Nutzungshinweise` record supplies the dataset-specific
license and recommended source text. The BBSR reference page returned HTTP 503
on the 2026-11-05 external recheck; the local workbook evidence and notice are
retained with the release.

Required release notice:

> Source: Bundesinstitut für Bau-, Stadt- und Raumforschung: Laufende
> Raumbeobachtung des BBSR; Datenlizenz Deutschland – Namensnennung – Version
> 2.0 (dl-de/by-2-0), https://www.govdata.de/dl-de/by-2-0; dataset:
> https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/downloads/raumgliederungen-referenzen-2025.xlsx?__blob=publicationFile&v=3.
> Data changed/processed into the four-category historical BBSR reference and
> combined with BNetzA charging data.

## State-map geometry

The local geometry is the low-resolution 16-state file from
[DeutschlandGeoJSON](https://github.com/isellsoap/deutschlandGeoJSON), with
upstream GIS-DATA / DIVA-GIS credit. The source repository identifies the
geometry under the [Unlicense](https://github.com/isellsoap/deutschlandGeoJSON/blob/main/LICENSE.md).
The exact source path, access date, coverage, coordinate system, and local
SHA-256 are recorded in
[`web/public/data/geo-attribution.md`](web/public/data/geo-attribution.md).

Required release notice:

> Source: DeutschlandGeoJSON, `2_bundeslaender/4_niedrig.geo.json`; GIS-DATA /
> DIVA-GIS credit retained; source repository:
> https://github.com/isellsoap/deutschlandGeoJSON; source license: Unlicense.
> The local asset is used only for 16-state visualization; its SHA-256 is
> recorded in `web/public/data/geo-attribution.md`.

## Exact public data inventory

All CSV and JSON dashboard files below are changed, aggregated, or combined
presentation outputs except for the copied map geometry and notice files.
Their exact hashes are retained so the public inventory is unambiguous.

| File | Shape | SHA-256 |
|---|---:|---|
| `data/exports/dashboard/national_charging_2026_09_30.csv` | 1 × 14 | `df9cd80325ec8faa7829aeb46ad3a755ff50d60c5872d97842a517af7508bf41` |
| `data/exports/dashboard/state_charging_2026_09_30.csv` | 16 × 15 | `df36137c44e61b0da8fb9c20e80ff6ce59abb6d2cd0891e5da9ed6daefd202e5` |
| `data/exports/dashboard/preparation/power_band_distribution_2026_09_30.csv` | 4 × 5 | `95df11bca202a77ff4fc092f8d6f2588c5f5bf821837ae976a7fb75d9a437016` |
| `data/exports/dashboard/preparation/equipment_status_breakdown_2026_09_30.csv` | 2 × 5 | `35c58ab18e1c7e1e04c3893bf22f75633f26a6b186f48c9deb589f29eae1a0ff` |
| `data/exports/dashboard/kba_national_stock_history.csv` | 33 × 10 | `48bc403b70954366eec1977a7e3c025b54cf69b601cd0902e4630978ff0dd024` |
| `data/exports/dashboard/state_ev_charging_comparison_2026.csv` | 16 × 28 | `8c2102cc3f32221f06f8f21eebe93039a4b42070cf65eda6f18e35187f9b9d62` |
| `data/exports/dashboard/bbsr_type_charging_2025_geography.csv` | 4 × 23 | `0f61f86cccbeb254027b8aed7ae5a29ad12a64d8cc91b6be7ee843d32d54b589` |
| `data/exports/dashboard/export_manifest.json` | manifest | `ac2eb6e928a5721f8175baf37d383685f2c5e0901fa07a40cf0475d41d06e4a5` |
| `web/public/data/dashboard.json` | runtime aggregate | `b89c39c1653ea3dbd942bb5ce2e2a88a4071756b2a1fd004d2a48ba78124496e` |
| `web/public/data/germany-states.geo.json` | 16 features | `9d5f5b14b48e262d2ce916cf7ab249f1342196e4dd0fde55a0af6132f995a54f` |
| `web/public/data/geo-attribution.md` | notice | `459ebc557940c22ddc5bff1c04e6e0f40221cba4f952971e9003147215e1dc81` |

## Release asset boundary

The public release includes only the four direct runtime branding files listed
above. All 34 audited visual-QA screenshots and the unused
`icon-192.png`, `icon-512.png`, and `icon-1024.png` files are excluded. No
additional screenshots or assets were added as part of this documentation
follow-up.
