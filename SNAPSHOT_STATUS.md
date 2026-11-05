# Snapshot status — Batch 42

Date: 2026-11-05

Result: **RELEASE_PUBLIC_VERIFIED**.

The sanitized public release is available at
<https://github.com/sonazariso/germany-ev-charging-dashboard>, with the
canonical dashboard at
<https://sonazariso.github.io/germany-ev-charging-dashboard/>. The release is
the independent zero-parent initial commit
`a04ce063b305e60d4b304efb02dc7fdaa7c84eb9`, and the specified manual Pages
workflow completed successfully in
[Actions run 42016860923](https://github.com/sonazariso/germany-ev-charging-dashboard/actions/runs/42016860923).

The published repository contains the sanitized dashboard source, validated
derived extracts, notices, local map geometry, direct runtime branding, and
deployment workflow. It is not the complete private upstream analytics
pipeline. Raw workbooks, DuckDB objects, internal reports, private reference
material, and the original development history are not included.

## Verified report routes

- `#national`
- `#geographic`
- `#urban-rural`
- `#fleet-charging`

The owner confirmed that all four reports opened on Mac and iPhone. This is an
owner-confirmed availability statement, not an independently performed device
or live functional-interaction test. Previous local mobile functional QA is
preserved separately in the upstream project documentation.

## Preserved release boundary

- The four approved direct runtime branding files remain byte-for-byte
  unchanged, with their exact SHA-256 values recorded in `ATTRIBUTION.md`.
- All 34 audited visual-QA screenshots remain excluded.
- `icon-192.png`, `icon-512.png`, and `icon-1024.png` remain excluded because
  they have no runtime or workflow dependency.
- No screenshots or other assets were added by this documentation follow-up.
- The source/data/KPI values, dates, analytical semantics, dashboard design,
  dependency versions, and ECharts `5.6.0` remain unchanged.

## Attribution record

`ATTRIBUTION.md` separates the owner’s declaration that the branding was
generated with ChatGPT, the pre-existing Adobe publish-kit export/byte-match
evidence, exact file identity, and service-level terms. It does not invent a
missing product, account, date, prompt, session, or generation history.

## Maintenance boundary

The manual Pages workflow remains the controlled deployment path. Re-run the
existing checks before a future release change, and revisit the accepted
`echarts@5.6.0` risk by 2026-12-04. This status does not authorize a
dependency update, redesign, data change, automatic push, or automatic
deployment.
