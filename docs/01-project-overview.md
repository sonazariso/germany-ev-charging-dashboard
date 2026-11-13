# 01 — Project overview: from question to portfolio deliverable

[← Back to README](../README.md) · [Next: data sources and model →](02-data-sources-and-model.md)

## Project statement

**Germany EV Charging Analytics** is a self-directed, Germany-wide portfolio project that explains the relationship between *published* charging infrastructure and *registered* electric-car stock while treating data grain, provenance, dates and administrative boundaries as first-class constraints. The final public deliverable is an interactive web dashboard, with all seven implemented views backed by validated static aggregate extracts.

## Problem and motivation

An analyst can easily make three plausible but incorrect claims: (1) an equipment row is one charge point, (2) joining a district-equipment table with every charging-point row preserves equipment counts, or (3) a July vehicle-stock value and a September infrastructure value describe the same moment. This project was designed to prevent these errors in the data model and in the dashboard narrative.

The guiding questions were:

- What is the footprint and declared-power mix of the published BNetzA charging register?
- How are charging points distributed across Germany's 16 states and four historical BBSR settlement classes?
- How did registered BEV and PHEV passenger-car stock change across the three 2026 KBA reference dates?
- Which state-level EV/charging comparisons can be shown as *context* without claiming sufficiency or causal relationships?
- What is the quality and coverage of the underlying geographic joins and published aggregates?

## Scope and success criteria

The analytical scope is **national Germany**, including every usable equipment row and populated charging-point slot in the chosen BNetzA source snapshot, all relevant KBA FZ 27 worksheets and periods in the working model, and the explicitly versioned BBSR 2025 settlement classification. The published dashboard is an **aggregated, privacy-screened subset**; it does not reproduce raw infrastructure records.

Success was defined by traceability, consistent grain, cross-source scope warnings, exact aggregate reconciliation, source date visibility, and an understandable interactive presentation. **Not in scope:** uptime, demand, charger availability, energy sold, public network coverage certification, public-policy effectiveness, and a historical panel of infrastructure observations.

## Major implementation stages

1. **Acquire and profile:** inventory official spreadsheets, source dates, hashes, worksheets, columns and row counts.
2. **Preserve and model:** load complete sources into local DuckDB `raw`, normalize the charging equipment versus point relationship in `core`, retain original KBA reporting structures.
3. **Reconcile and contextualize:** validate totals and key uniqueness, harmonize state/district labels where evidence supports it, keep provisional mappings and Trier's shared registration-region grain explicit.
4. **Extend geography:** derive a charging-only BBSR historical target-unit comparison and resolve the 401-current-components to 400-historical-units relationship without manufacturing vehicle-stock joins.
5. **Analyze:** investigate charging power, operator mix, regional patterns, KBA stock trends, dated EV-to-charging state profiles, and temporal sensitivity.
6. **Gate KPIs:** classify proposed measures as headline-ready, date-qualified, context, exploratory, or unsupported before publication.
7. **Prepare extracts:** build deterministic, source-labelled aggregate CSVs and a runtime JSON contract.
8. **Present and deliver:** implement interactive responsive charts, state map, report navigation, quality notes and privacy-safe operator view; deploy via GitHub Pages.

The full [development journey](07-development-journey.md) records the supporting phases and decisions. The published artifacts are the rightmost part of this workflow; upstream source-ingestion and database implementations remain in a separate project.

## What was delivered

A static React/TypeScript dashboard with six numbered analytical reports and one Data Quality & Methodology view, published with GitHub Pages; aggregated CSV and JSON contracts with manifest hashes; source attribution; a local 16-state map; browser-side interaction; source-aware checks and readable case-study documentation.

## What was *not* delivered here

There is no packaged DuckDB database, upstream Python ETL, original spreadsheets, Tableau workbook, raw equipment-level addresses/IDs/coordinates, or live source connection in this public repository. The documentation explains how the analytical stages were performed; **running this repository reproduces the visualization layer only**, not the full original ingestion.

## Honest outcome

This work demonstrates source literacy, data modeling, reconciliation, domain-specific limitations, deterministic frontend data preparation, interactive visualization and controlled publication. It does **not** establish which districts need new chargers or whether the infrastructure is adequate, because these conclusions require usage, coverage, availability and demand evidence that is not in the source files.
