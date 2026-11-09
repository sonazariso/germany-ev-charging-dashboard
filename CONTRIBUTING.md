# Contributing

This repository contains a sanitized static dashboard snapshot. Contributions
must preserve the source dates, analytical grains, privacy boundary, and
limitations documented in [README.md](README.md) and
[ATTRIBUTION.md](ATTRIBUTION.md).

## Before opening a change

- Do not add raw workbooks, DuckDB files/WALs, private notes, uncontrolled
  exports, credentials, machine-specific paths, screenshots, or unused
  branding assets.
- Keep equipment records separate from charging-point slots.
- Keep KBA registered stock separate from the charging-only BBSR geography.
- Do not expose individual or uncertain operator labels, source identifiers,
  addresses, coordinates, EVSE IDs, Public Keys, or other row-level fields.
- Do not add Reports 06 or 08 without an approved scope change.

## Validate web changes

From `web/`:

```bash
npm ci
npm run check
npm run build
```

For a GitHub Pages rehearsal, use:

```bash
VITE_BASE_PATH=/germany-ev-charging-dashboard/ npm run build
```

Inspect the actual running dashboard at all seven hash routes, including the
responsive layout and browser console. Keep the workflow manual-only.

## Publication boundary

Keep commits local unless the owner explicitly approves a remote action,
upload, push, or deployment. Do not rewrite history or modify the original
private analytics repository from this sanitized snapshot.
