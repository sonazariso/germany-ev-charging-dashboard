# Changelog

## Unreleased — operator display-name correction

- Implemented the three approved source-row-scoped public display-name mappings.
- Added read-only DuckDB source-row, fingerprint, measure, duplicate, orphan,
  privacy and output-contract regression coverage.
- Added a fail-closed frontend check for contact-like published operator labels.
- Regenerated the operator CSV, manifest entry and browser dashboard JSON.
- Confirmed the previous candidate and new CSV are byte-identical; the correct
  deterministic CSV hash is `6ed9759e8a9383ce1dca04fa214d66f4eb4b69dfcc0bd986ebe31926dcf08ced`.
- Local checks and the production build pass; production merge, deployment and
  live verification remain pending.
