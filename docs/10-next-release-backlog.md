# Next release backlog: operator display-name correction

Status: **IMPLEMENTED LOCALLY / PENDING PRODUCTION**

The next Dashboard development and release cycle should separate verified organization display names from contact-like fragments present in the BNetzA `Betreiber` source field. The correction is implemented and validated in the isolated branch `fix/operator-normalization-20261208`, but it is not production-closed.

## Approved mappings

| BNetzA source rows | Approved public display name | Equipment | Charging points |
| --- | --- | ---: | ---: |
| B49927–B49932, B49962 | `Hotel Townhouse Dahlewitz GmbH & Co.` | 7 | 7 |
| B76538–B76539 | `Gemeinde Holdorf` | 2 | 4 |
| B112353 | `Autohaus Tiedemann GmbH & Co. KG` | 1 | 2 |

Source snapshot: BNetzA `2026-09-30`, source ID `bnetza_charging_2026_09_30`.

The mappings are source-row-scoped and apply only to these three verified organization groups. They must not be implemented as broad string replacement.

## Candidate evidence

The isolated normalization candidate produced the following hashes:

- Candidate `operator_charging_2026_09_30.csv`: `6ed9759e8a9383ce1dca04fa214d66f4eb4b69dfcc0bd986ebe31926dcf08ced`
- Candidate `web/public/data/dashboard.json`: `1fc7039d0caf0ece515f4754f08ba3872a67a7d9815e34a81c7911582e093999`

The previously supplied task instruction contained a different CSV hash
(`6ed9759e8a9383ce1dca04fa214d66f4eb4b69cc0bd986ebe31926dcf08ced`). The
byte-level diagnosis on 2026-12-08 found no difference between the previous
candidate and the new generated CSV: both are 546,230-byte UTF-8 files with
LF-only endings, a final newline, the same header, ordered records, quoting and
parsed content. The candidate and the independent Analytics copy both produce
`6ed9759e8a9383ce1dca04fa214d66f4eb4b69dfcc0bd986ebe31926dcf08ced`.
The earlier `...b69cc0...` value is preserved here as historical instruction
evidence; it is not the hash of either candidate file. The JSON hash matches
exactly.

Candidate validation passed:

- Three approved source groups, fingerprints, rows, states and measures verified.
- Equipment: `117,662`.
- Charging points: `211,253`.
- Normal charging points: `156,155`.
- Fast charging points: `55,098`.
- Operator export rows: `7,139`.
- Distinct operator labels: `5,756`.
- All 16 federal-state reconciliations passed.
- Exactly three public labels changed in the candidate.
- No published operator label contains an email-like or URL-like fragment.
- CSV and JSON schemas remained unchanged.
- BNetzA and KBA source dates remained unchanged.
- Report 04, Report 05 and Report 07 tests passed.
- TypeScript checks and the isolated production build passed.

The candidate build emitted the existing large JavaScript chunk warning. The isolated dependency install also reported one moderate npm audit finding. Neither issue changed the active repository.

## Required implementation tests

The next release must add or retain regression coverage for:

1. Exact source ID and Excel row references for all three mappings.
2. Original operator-label fingerprints before normalization.
3. Exact approved display names and exact equipment/point counts.
4. Exactly three intended label changes, with no unrelated operator renaming.
5. No organization-name suppression: these three verified companies remain published and are not moved to the withheld-operator aggregate.
6. Failure when an unknown contact-like label would otherwise enter the published operator export.
7. Zero email-like, URL-like or other contact fragments in published operator labels.
8. CSV and JSON schema, row-count and source-date stability.
9. National totals and all 16 federal-state totals.
10. Equipment-to-point relationship, duplicate-key and orphan checks.
11. Operator CSV, dashboard JSON and release-manifest hash validation.
12. Existing Report 04, Report 05, Report 07, TypeScript and production-build checks.

The isolated implementation passed the source-derived operator regression,
two deterministic generations, Report 04/05/07 checks, TypeScript validation
and the production build on 2026-12-08. No production deployment or
live-dashboard verification has been performed for this correction.

## Preservation requirements

- Keep raw BNetzA `Betreiber` values unchanged in source workbooks, raw DuckDB data and historical evidence.
- Do not create a public contact field.
- Preserve all historical CSV and JSON outputs until a separately approved release replaces the current candidate.
- Update only the affected operator export and its corresponding manifest entry when implementation is approved.
- Preserve unrelated manifest entries, source dates, source provenance and dashboard data.
- Treat Analytics and Dashboard as independent repositories. Review and apply their corresponding changes separately.
- Do not modify SQL Server or Power BI artifacts as part of the Dashboard correction.

## Next action

Create the reviewed PR and complete the normal merge, deployment and
live-dashboard verification workflow. Keep this item **OPEN / PENDING** until
the active Dashboard release has passed the required tests and received
separate release approval.
