# Changelog

## 2026-12-08 — operator display-name correction

- Implemented the three approved source-row-scoped public display-name mappings.
- Added read-only DuckDB source-row, fingerprint, measure, duplicate, orphan,
  privacy and output-contract regression coverage.
- Added a fail-closed frontend check for contact-like published operator labels.
- Regenerated the operator CSV, manifest entry and browser dashboard JSON.
- Confirmed the previous candidate and new CSV are byte-identical; the correct
  deterministic CSV hash is `6ed9759e8a9383ce1dca04fa214d66f4eb4b69dfcc0bd986ebe31926dcf08ced`.
- PR #2 merged as `f86b0cf4e87ca75f7a6f80a744ad5a74acfa9f4c`.
- GitHub Pages workflow #4 succeeded in 38 seconds; browser screenshots
  verified the three corrected labels and their measures in Report 07.
