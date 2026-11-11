# Security and responsible disclosure

The project is a local analytics repository. It is not a hosted service and
does not accept credentials, telemetry, or live user data.

Do not commit or publish:

- API keys, tokens, passwords, cookies, private keys, or `.env` files;
- raw source workbooks, DuckDB databases/WAL files, backups, temporary files,
  uncontrolled exports, or private/local-language notes;
- personal filesystem paths or machine-specific settings;
- source-derived identifiers or coordinates unless the publication review
  explicitly approves the field and its applicable license.

If a sensitive file is found in the current tree or Git history, stop the
publication process. Preserve a verified backup, notify the project owner
through a private channel, and agree on any history-cleanup procedure before
rewriting history. Do not disclose the sensitive value in an issue or report.

This repository has no public security contact configured yet. Until one is
added, use the project owner’s private channel rather than a public issue for
potentially sensitive findings.

## Release-candidate dependency notice

During Batch 51 validation on 2026-11-11, `npm audit` reported one moderate
XSS advisory affecting the runtime dependency `echarts@5.6.0`. The candidate
retains ECharts `5.6.0` under the approved compatibility boundary; npm’s
suggested fix upgrades to `6.1.0` and is a breaking change. No dependency
upgrade was made in this release candidate. Reassess this advisory before
deployment.
