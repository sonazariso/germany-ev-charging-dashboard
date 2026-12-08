# 03 — Quality framework, reconciliation and KPI dictionary

[← Sources and model](02-data-sources-and-model.md) · [Next: findings →](04-analytical-findings.md)

## Why quality gates come before the dashboard

The project first verifies *row identity*, *numerical reconciliation*, *date compatibility*, *geographic compatibility*, *presentation safety* and *privacy*. A KPI that is numerically correct can still be misleading if it combines incompatible measurement dates or subtly different administrative regions.

## Validated reconciliation outcomes

| Check | Verified result | Why it matters |
| --- | ---: | --- |
| Normalized BNetzA equipment | **117,662** | Equipment is not point grain |
| Populated charging-point slots | **211,253** | Count of populated slots, not connectors |
| Source-declared point total | **211,253** | Exact agreement with extracted populated slots |
| Equipment-level point mismatches | **0** | Validated for this snapshot |
| Orphan points; duplicate equipment / point keys | **0; 0 / 0** | Stable source-aware joins |
| Point slots with no parseable maximum power | **0** | 100% of published point slots classified |
| Normal + fast point slots | **156,155 + 55,098 = 211,253** | Exhaustive, disjoint 22-kW threshold |
| Four exclusive power bands | **156,155 + 14,148 + 34,000 + 6,950 = 211,253** | No double-counted points |
| Federal states | **16** | Explicit state scope |
| KBA state stock contract | **16 × 3 = 48 rows** | Identical state/date grain |
| KBA national stock history | **33 distinct observations** | Avoid repeated worksheet snapshots |
| Historical BBSR districts | **400 targets from 401 source components** | Correct boundary vintage |
| GeoJSON map features | **16** | Exact state membership |
| Privacy-screened operator extract | **7,139 rows / 5,756 public buckets** | Suppresses personal/uncertain labels |

Data preparation checks the export-manifest hashes, declared dimensions, source dates, duplicate keys, state memberships, totals, KBA history and BBSR 400/401 relationship before generating the browser JSON. Report 04/05/07 contract scripts and TypeScript checks are included under `web/`.

## KPI definitions and denominator controls

| KPI | Definition | Grain / guardrail |
| --- | --- | --- |
| Equipment count | Count of unique published equipment rows | One row per equipment, 2026-09-30 |
| Charging-point slots | Count of populated point slots after equipment expansion | Point grain, not connector count |
| Declared equipment nominal MW | `SUM(equipment_nominal_power_kw) / 1000` | Equipment rows only; not energy delivered |
| Maximum declared point power | Parse each point's power text (including semicolon-separated tokens and decimal-comma forms), select its **maximum** valid kW value | Classify each point once; do not sum connectors |
| Normal point share | Point slots with maximum power **≤22 kW** / all classified point slots × 100 | 156,155 / 211,253 = 73.92% |
| Fast point share | Point slots with maximum power **>22 kW** / all point slots × 100 | 55,098 / 211,253 = 26.08% |
| High-power count | Point slots with maximum power **≥150 kW** | 40,950; nested in `>22 kW` |
| Ultra-fast count | Point slots with maximum power **≥350 kW** | 6,950; nested in `≥150 kW` |
| Exclusive fast band | **>22 and <150 kW** | 14,148; part of four-way distribution |
| Exclusive high-power band | **≥150 and <350 kW** | 34,000; part of four-way distribution |
| BEV penetration | `BEV passenger-car stock / total passenger-car stock × 100` | Same KBA geography and reference date |
| PHEV penetration | `PHEV passenger-car stock / total passenger-car stock × 100` | Same KBA geography and reference date |
| BEV stock growth | `(current BEV stock − earlier BEV stock) / earlier BEV stock × 100` | Stock change, not new sales; same geography |
| BEVs per registered charging-point slot | `KBA 16-state BEV stock / BNetzA 16-state point slots` | **Context only:** KBA 2026-07-01 / BNetzA 2026-09-30, incomplete source coverage |
| State-share difference (percentage points) | `state share of 16-state BEV stock − state share of all registered charging-point slots` | **Exploratory composition comparison**, not adequacy or shortage |
| Operator label share | Public operator-label bucket count / selected-scope equipment or point total | Source labels are not unique verified companies |

**Important:** `≥150 kW` and `≥350 kW` nested counts must **not** be added to the `>22 kW` fast count. Only the **four mutually exclusive** display bands sum to all points.

## KPI publication decision framework

The upstream readiness audit classified **59 candidate KPIs**:

| Status | Count | Allowed interpretation |
| --- | ---: | --- |
| `HEADLINE_READY` | 16 | Single-source descriptive KPI with validated grain and formula |
| `HEADLINE_READY_WITH_DATES` | 11 | Headline only alongside conspicuous data dates/vintage |
| `CONTEXT_ONLY` | 8 | Requires a prominent scope or coverage caveat |
| `EXPLORATORY` | 17 | Research/comparison; do not imply causality, quality or shortage |
| `NOT_SUPPORTED` | 7 | Not publishable as a supported finding with available inputs |

The public dashboard exposes a deliberately limited selection, not all 59 proposed KPIs.

## Geographic verification controls

The source-aware BNetzA-to-KBA registration-region crosswalk contains **401 rows mapping to 400 KBA reporting regions**. **24 operational source mappings remain explicitly provisional** (22 documented aliases and two shared Trier source rows); their interpretation must not be silently upgraded to official universal code equivalence. The 400-unit historical BBSR target is a different geography.

## Cross-source safeguards

- KBA `Deutschland` July BEVs: **2,365,047**; named 16-state July BEVs: **2,362,218**; residual `Sonstige`: **2,829**. All three numbers are retained rather than forcing reconciliation by allocation.
- State-level comparisons pair **July 1** KBA stock with **September 30** BNetzA infrastructure (91 days apart). A ratio can be arithmetically correct but is **not** a contemporaneous adequacy measure.
- Historical BBSR geometry is **December 31, 2025**; it is applied for charging-only descriptions of the September 2026 register, not for BBSR-category vehicle stock or an official 2026 Hanau category.
- Trier's combined KBA registration region is aggregated before the stock join; stock is not duplicated.
- A September-survivor cohort of equipment commissioned by July 1 is **not** a true July snapshot. Commissioning dates and a later-surviving-record cohort cannot reconstruct all historical chargers.

## Privacy and public-extract controls

Public operator data are aggregated by trimmed source label (or withheld bucket), state and BNetzA date. The three approved organization display names are source-row-scoped derived labels; they do not change raw `Betreiber` evidence or assert a broad legal-entity normalization. Individual, sole-trader, family or otherwise uncertain labels are conservatively grouped into `Withheld individual operators`: **12,867 equipment** and **19,936 point slots**. The export does not publish individual operator names, equipment or EVSE IDs, exact addresses, coordinates, public keys or point source IDs. A published operator label is not asserted to identify one legal company.

## Reproducibility evidence

The committed [manifest](../data/exports/dashboard/export_manifest.json) records expected CSV row/column counts and SHA-256 hashes. `npm run check` invokes deterministic data preparation and report-specific contract checks; `npm run build` requires TypeScript validation and a Vite production build. The completed GitHub Pages workflow demonstrates that those public-bundle checks ran successfully for the deployed commit. This is **not** a claim that official source downloads or the original DuckDB ingestion can be independently rerun from this repository.
