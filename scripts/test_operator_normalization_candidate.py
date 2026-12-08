#!/usr/bin/env python3
"""Regression checks for the approved source-row-scoped operator mappings."""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import re
from collections import defaultdict
from pathlib import Path
from types import ModuleType

import duckdb


ROOT = Path(__file__).resolve().parents[1]
EXPORT_PATH = ROOT / "data/exports/dashboard/operator_charging_2026_09_30.csv"
MANIFEST_PATH = ROOT / "data/exports/dashboard/export_manifest.json"
DASHBOARD_PATH = ROOT / "web/public/data/dashboard.json"
FIELDS = [
    "operator_label",
    "operator_privacy_status",
    "bnetza_reference_date",
    "state_name",
    "equipment_count",
    "charging_point_count",
    "normal_charging_point_count",
    "fast_charging_point_count",
]
CONTACT = re.compile(r"(?:@|https?://|www\.)", re.IGNORECASE)
EXPECTED_OPERATOR_CSV_SHA256 = "6ed9759e8a9383ce1dca04fa214d66f4eb4b69dfcc0bd986ebe31926dcf08ced"
EXPECTED_JSON_SHA256 = "1fc7039d0caf0ece515f4754f08ba3872a67a7d9815e34a81c7911582e093999"
APPROVED = {
    "45170b74513bdf5566938b62c00f0ae30acdb62002d55d13a6452e6f24855479": (
        "Hotel Townhouse Dahlewitz GmbH & Co.",
        {49927, 49928, 49929, 49930, 49931, 49932, 49962},
        "Brandenburg",
        7,
        7,
    ),
    "0ce9e663832e260bd963baa93ebbce0a255561c0e5334b263089cfc1760a485e": (
        "Gemeinde Holdorf",
        {76538, 76539},
        "Niedersachsen",
        2,
        4,
    ),
    "8ac10d55b48bc87f4c912c2d0257a3364ccac2b14ea73ec894fcf5a977bcf663": (
        "Autohaus Tiedemann GmbH & Co. KG",
        {112353},
        "Schleswig-Holstein",
        1,
        2,
    ),
}


def fail(message: str) -> None:
    raise AssertionError(message)


def load_exporter() -> ModuleType:
    spec = importlib.util.spec_from_file_location("operator_exporter", ROOT / "scripts/22_prepare_operator_export.py")
    if spec is None or spec.loader is None:
        fail("Could not load operator exporter")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            fail("Operator CSV schema changed")
        return list(reader)


def source_checks(exporter: ModuleType) -> list[dict[str, object]]:
    connection = duckdb.connect(str(exporter.DATABASE), read_only=True)
    try:
        rows = connection.execute(
            """
            SELECT excel_row, operator_name, source_id, state_name, declared_point_count
            FROM core.charging_equipment
            WHERE source_id = ?
            ORDER BY excel_row
            """,
            [exporter.SOURCE_ID],
        ).fetchall()
        if len(rows) != 117662:
            fail("DuckDB equipment count changed")
        for fingerprint, (name, refs, state, equipment, points) in APPROVED.items():
            matching = [row for row in rows if hashlib.sha256(str(row[1]).encode("utf-8")).hexdigest() == fingerprint]
            if {int(row[0]) for row in matching} != refs or {row[2] for row in matching} != {exporter.SOURCE_ID}:
                fail(f"Approved source identity changed for {name}")
            if {row[3] for row in matching} != {state} or len(matching) != equipment:
                fail(f"Approved source measures changed for {name}")
            if sum(int(row[4]) for row in matching) != points:
                fail(f"Approved point count changed for {name}")
        point_count = connection.execute(
            "SELECT COUNT(*) FROM core.charging_point WHERE source_id = ?", [exporter.SOURCE_ID]
        ).fetchone()[0]
        if point_count != 211253:
            fail("DuckDB charging-point count changed")
        raw_rows, integrity = exporter.load_raw_operator_metrics(connection)
        if integrity != {"point_rows": 211253, "duplicate_point_keys": 0, "orphan_equipment_keys": 0, "mismatches": 0}:
            fail(f"Equipment-to-point integrity changed: {integrity}")
        return raw_rows
    finally:
        connection.close()


def expected_rows(exporter: ModuleType, raw_rows: list[dict[str, object]]) -> list[dict[str, str]]:
    configured = {
        fingerprint: (
            specification["display_name"],
            set(specification["source_rows"]),
            specification["state_name"],
            int(specification["equipment_count"]),
            int(specification["charging_point_count"]),
        )
        for fingerprint, specification in exporter.APPROVED_NORMALIZATIONS.items()
    }
    if configured != APPROVED:
        fail("Approved normalization specification changed")
    rows, totals = exporter.build_public_rows(raw_rows)
    if totals["equipment_count"] != 117662 or totals["charging_point_count"] != 211253:
        fail("Expected operator totals changed")
    return [{field: str(row[field]) for field in FIELDS} for row in rows]


def output_checks(candidate: list[dict[str, str]], expected: list[dict[str, str]]) -> None:
    if candidate != expected:
        fail("Operator output differs from the source-derived expected rows")
    if len(candidate) != 7139 or len({row["operator_label"] for row in candidate}) != 5756:
        fail("Candidate row or distinct-label count changed")
    expected_totals = {
        "equipment_count": 117662,
        "charging_point_count": 211253,
        "normal_charging_point_count": 156155,
        "fast_charging_point_count": 55098,
    }
    if {field: sum(int(row[field]) for row in candidate) for field in expected_totals} != expected_totals:
        fail("Candidate national totals changed")
    if any(row["bnetza_reference_date"] != "2026-09-30" for row in candidate):
        fail("Candidate source date changed")
    if any(CONTACT.search(row["operator_label"]) for row in candidate if row["operator_privacy_status"] == "PUBLISHED_LABEL"):
        fail("Contact-like fragment remains in published labels")
    approved_names = {specification[0] for specification in APPROVED.values()}
    published_names = {row["operator_label"] for row in candidate if row["operator_privacy_status"] == "PUBLISHED_LABEL"}
    if not approved_names.issubset(published_names):
        fail("An approved organization was suppressed")


def dashboard_checks() -> None:
    data = json.loads(DASHBOARD_PATH.read_text(encoding="utf-8"))
    operators = data.get("operators", [])
    states = data.get("stateCharging", [])
    if len(operators) != 7139 or len(states) != 16:
        fail("Dashboard JSON contract changed")
    if hashlib.sha256(DASHBOARD_PATH.read_bytes()).hexdigest() != EXPECTED_JSON_SHA256:
        fail("Dashboard JSON hash differs from the validated candidate")
    by_state = defaultdict(lambda: {"equipmentCount": 0, "chargingPointCount": 0, "normalChargingPointCount": 0, "fastChargingPointCount": 0})
    for row in operators:
        for field in by_state[row["stateName"]]:
            by_state[row["stateName"]][field] += int(row[field])
    for state in states:
        if by_state[state["stateName"]] != {field: state[field] for field in by_state[state["stateName"]]}:
            fail(f"Federal-state reconciliation changed for {state['stateName']}")


def manifest_checks() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    entry = next((item for item in manifest["exports"] if item["filename"] == EXPORT_PATH.name), None)
    if entry is None:
        fail("Operator export manifest entry missing")
    actual_hash = hashlib.sha256(EXPORT_PATH.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_OPERATOR_CSV_SHA256:
        fail("Operator CSV hash differs from the deterministic validated output")
    if entry["sha256"] != actual_hash or entry["row_count"] != 7139 or entry["column_count"] != 8:
        fail("Operator export manifest does not match the generated CSV")


def unknown_contact_guard(exporter: ModuleType) -> None:
    saved = {
        field: getattr(exporter, field)
        for field in ("EXPECTED_EQUIPMENT", "EXPECTED_POINTS", "EXPECTED_NORMAL_POINTS", "EXPECTED_FAST_POINTS")
    }
    try:
        exporter.EXPECTED_EQUIPMENT = 1
        exporter.EXPECTED_POINTS = 1
        exporter.EXPECTED_NORMAL_POINTS = 1
        exporter.EXPECTED_FAST_POINTS = 0
        try:
            exporter.build_public_rows(
                [{
                    "raw_operator_label": "Example GmbH @example.org",
                    "state_name": "Brandenburg",
                    "equipment_count": 1,
                    "charging_point_count": 1,
                    "normal_charging_point_count": 1,
                    "fast_charging_point_count": 0,
                }]
            )
        except exporter.ExportError as exc:
            if "contact-like" not in str(exc):
                fail(f"Unknown contact-like label failed for the wrong reason: {exc}")
        else:
            fail("Unknown contact-like published label was not rejected")
    finally:
        for field, value in saved.items():
            setattr(exporter, field, value)


def main() -> None:
    exporter = load_exporter()
    raw_rows = source_checks(exporter)
    expected = expected_rows(exporter, raw_rows)
    candidate = read_csv(EXPORT_PATH)
    output_checks(candidate, expected)
    dashboard_checks()
    manifest_checks()
    unknown_contact_guard(exporter)
    print(json.dumps({
        "status": "PASS",
        "approved_groups": 3,
        "changed_public_labels": 3,
        "operator_rows": 7139,
        "operator_labels": 5756,
        "contact_like_published_labels": 0,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
