# 09 — Glossary of domain and technical terms

[← Case study](08-portfolio-case-study.md) · [Back to README](../README.md)

| Term | Meaning in this project |
| --- | --- |
| **BNetzA** | *Bundesnetzagentur*, publisher of the selected public charging infrastructure register |
| **Ladesäulenregister** | Published, date-specific BNetzA charging equipment register; not an exhaustive census of every public charger |
| **Charging equipment** | A published equipment row; may contain multiple charging-point slots |
| **Charging point / point slot** | A populated per-equipment charging-point field, not necessarily a connector or simultaneous usable outlet |
| **Declared nominal equipment power** | Equipment-level kW value; not energy delivered or verified power at time of use |
| **Maximum declared point power** | Maximum valid kW token parsed from a point's power text, used to classify that point once |
| **Normal / fast / HPC** | Normal: ≤22 kW; fast: >22 kW; high-power count: ≥150 kW; ultra-fast count: ≥350 kW |
| **KBA** | *Kraftfahrt-Bundesamt*, publisher of vehicle registration stock statistics |
| **FZ 27** | KBA collection of vehicle stock tables used for registered passenger-car, BEV and PHEV measures |
| **BEV** | Battery-electric vehicle; in this project, registered BEV passenger-car stock |
| **PHEV** | Plug-in hybrid electric vehicle; in this project, registered PHEV passenger-car stock |
| **Registered stock (`Bestand`)** | Cars registered on a particular date; not sales or registrations during the interval |
| **Penetration** | A vehicle-stock share, e.g. BEVs divided by passenger-car stock at the same date/geography |
| **BBSR** | *Bundesinstitut für Bau-, Stadt- und Raumforschung*, source for a historical four-class settlement typology |
| **Kreis / Kreisregion** | Administrative district / BBSR geographic grouping; not always interchangeable with KBA registration-region keys |
| **KBA registration region** | Reporting region used by KBA; Trier is a documented combined-region exception |
| **`Sonstige`** | Official KBA national residual outside the 16 named state-sum comparisons; not allocated by inference |
| **Data grain** | What one record represents (equipment, point slot, state/date, KBA region/date, historical BBSR target, etc.) |
| **Aggregate before join** | Summarize measures to a compatible key first, avoiding duplicate facts in a one-to-many join |
| **Crosswalk** | Documented mapping between source geographies, with status/quality flags |
| **Source vintage** | The date defining a dataset or geographic boundary; e.g. 2025 BBSR geography versus 2026 charging records |
| **Context-only KPI** | Numerically defined indicator requiring conspicuous coverage/date/grain caveats; not a headline adequacy conclusion |
| **ETL / analytical pipeline** | Extract, transform and prepare source data for governed reporting; the original upstream pipeline is not shipped here |
| **DuckDB** | Local analytical SQL database used in the original project to preserve and analyze source data |
| **CSV export contract** | Committed aggregate file with validated grain, row count, schema, date and SHA-256 fingerprint |
| **GeoJSON** | Local geographic polygon asset used for rendering 16 state map features, not calculating official numeric statistics |
| **Static web dashboard** | Browser application powered by committed JSON/GeoJSON rather than real-time source connections |
| **Operator source label** | Text as published in the source; not necessarily a normalized, unique legal entity |
| **Withheld operator bucket** | Fixed aggregate public label used to avoid exposing individual/uncertain operator identities |
