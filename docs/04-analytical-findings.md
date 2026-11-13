# 04 — Evidence-led analytical findings

[← Quality & KPIs](03-data-quality-and-kpis.md) · [Next: dashboard guide →](05-dashboard-guide.md)

This report highlights **verified descriptive patterns**, not a causal, demand, availability or charger-sufficiency model. Every number is conditional on the named source and reference date. Values are from the validated project analytical baseline and committed dashboard CSVs.

## 1. Published infrastructure snapshot — 30 September 2026

| Measure | Value | Interpretation |
| --- | ---: | --- |
| Equipment rows | **117,662** | Published register records, not physical sites |
| Populated point slots | **211,253** | Point slots rather than connectors |
| Equipment nominal power | **9,215.4173 MW** | Declared equipment capacity, not energy delivered |
| Equipment marked `In Betrieb` | **117,642** | Source status label, not verified real-time uptime |
| Equipment marked `In Wartung` | **20** | Source status label in this snapshot |
| Fast point slots, >22 kW | **55,098 (26.08%)** | One classification per point |
| Point slots ≥150 kW | **40,950 (19.38%)** | Subset of the 55,098 fast slots |
| Point slots ≥350 kW | **6,950 (3.29%)** | Subset of the ≥150 kW slots |

### Mutually exclusive power composition

| Maximum declared power band | Point slots | Share |
| --- | ---: | ---: |
| Normal ≤22 kW | 156,155 | 73.92% |
| Fast >22 and <150 kW | 14,148 | 6.70% |
| High-power ≥150 and <350 kW | 34,000 | 16.09% |
| Ultra-fast ≥350 kW | 6,950 | 3.29% |
| **All point slots** | **211,253** | **100%** |

These describe **declared technical characteristics in one published register**, not how often chargers are used or whether a vehicle can charge at that speed in practice.

## 2. Registered EV stock — KBA 2026 snapshots

The aligned **16-state** KBA passenger-car stock series is:

| KBA reference | Passenger cars | BEV stock | PHEV stock | BEV penetration |
| --- | ---: | ---: | ---: | ---: |
| 2026-01-01 | 49,436,020 | 2,031,870 | 1,121,516 | 4.11% |
| 2026-04-01 | 49,494,647 | 2,167,111 | 1,165,933 | 4.38% |
| 2026-07-01 | 49,644,855 | 2,362,218 | 1,225,241 | 4.76% |

From 1 January to 1 July 2026, the **same 16-state** registered BEV stock increased **330,348 (+16.26%)**. This is a difference between stock observations, not the number of registrations, sales, charging sessions or individual new drivers.

KBA's separate official **`Deutschland`** July record contains **2,365,047 BEVs**, of which **2,829** fall under `Sonstige`, and therefore should not be joined directly to only the 16 named state charging rows. The committed national-history series contains **33 date-specific observations** and reflects its own national reporting scope.

## 3. State-level patterns and comparison caveats

- In the validated state infrastructure export, **Nordrhein-Westfalen has 41,536 registered point slots**, the largest state count in the reported snapshot.
- In the validated July state stock analysis, **Hamburg has approximately 5.97% BEV penetration**, the highest state percentage in that comparison.
- **Sachsen-Anhalt has approximately 39.89% fast-point share**, the highest share in the reported state charging comparison.
- A **16-state** descriptive benchmark is `2,362,218 / 211,253 ≈ 11.18 registered BEVs per reported point slot`. It is **context-only** and cannot prove whether an area has too few or too many chargers. The KBA numerator is dated July; the BNetzA denominator is dated September, and not all chargers are represented by the published register.

States with high absolute counts need not have the highest shares. Comparisons of count, percent mix and BEV stock should be shown separately to avoid implying that population size or vehicle registrations have been controlled for.

## 4. Historic BBSR urban/rural classification: charging only

The four-category **BBSR 2025 target geography** contains **400 historical district units** reconstructed from **401 current BNetzA source components**. The following numbers use BNetzA September 2026 charging data assigned to *historical* BBSR categories; they do not imply that the BBSR reference is a 2026 vehicle-stock geography.

| Historical type | Units | Equipment | Point slots | Fast share within type |
| --- | ---: | ---: | ---: | ---: |
| 1 — Large independent cities (`kreisfreie Großstadt`) | 68 | 39,789 | 69,863 | 18.75% |
| 2 — Urban districts (`städtischer Kreis`) | 131 | 42,191 | 77,986 | 26.82% |
| 3 — Rural districts with concentration tendencies | 98 | 18,042 | 32,342 | 32.63% |
| 4 — Sparsely populated rural districts | 103 | 17,640 | 31,062 | 33.88% |
| **Total** | **400** | **117,662** | **211,253** | **26.08% overall** |

In these source-bound groupings, the percentage of point slots classified as fast is higher in the two rural categories than in large cities. This is **descriptive composition**, not per-capita charging access, service coverage, journey demand, or an environmental/urban policy effect. In particular, category totals and unit-level averages answer different questions; the project investigated weighted versus unweighted measures to avoid conflating them.

## 5. Operator-label landscape, with privacy protections

The public operator extract contains **7,139 aggregated state/label rows** and **5,756 public label buckets**. **12,867 equipment records** and **19,936 point slots** are retained under the `Withheld individual operators` label rather than revealing uncertain or personal source names. This keeps total counts reconciled while allowing a limited analysis of published operator labels by state. The dashboard deliberately does not claim distinct legal-entity ownership or normalized market share.

## 6. Findings that must **not** be claimed

This project cannot show installed versus actually working chargers, throughput, energy delivered, queue length, charging demand, driver travel patterns, investment adequacy, causal effects on EV adoption, local per-capita access or nationwide full-network census. A commissioning-date filter of September-surviving equipment also cannot generate an authentic earlier-month infrastructure snapshot.

**Where to verify these numbers:** [public aggregate CSV contracts](../data/exports/dashboard/) and their [manifest](../data/exports/dashboard/export_manifest.json), with source statements in [ATTRIBUTION.md](../ATTRIBUTION.md). For a full methodology reference, see [quality & KPIs](03-data-quality-and-kpis.md) and [source/model documentation](02-data-sources-and-model.md).
