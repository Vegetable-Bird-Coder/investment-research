#!/usr/bin/env python3
"""Validate the project's JSONL investment evidence ledger format."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


CLASSIFICATIONS = {"fact", "inference", "assumption", "unknown"}
STATUSES = {
    "supported",
    "partially_supported",
    "contradicted",
    "unverified",
    "open",
}
CONFIDENCE_LEVELS = {"high", "medium", "low"}
SOURCE_TIERS = {"S1", "S2", "S3", "S4"}
SOURCE_INDEPENDENCE = {"company", "counterparty", "independent", "unknown"}
ASSUMPTION_SCENARIOS = {"downside", "base", "upside", "sensitivity", "shared"}
UNKNOWN_PRIORITIES = {"P0", "P1", "P2"}


def parse_date(value: Any, field: str, errors: list[str]) -> None:
    if not isinstance(value, str):
        errors.append(f"{field} must be an ISO date string")
        return
    try:
        date.fromisoformat(value)
    except ValueError:
        errors.append(f"{field} must use YYYY-MM-DD")


def nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_source(source: Any, prefix: str, errors: list[str], warnings: list[str]) -> None:
    if not isinstance(source, dict):
        errors.append(f"{prefix}.source must be an object")
        return

    for field in (
        "title",
        "publisher",
        "source_tier",
        "independence",
        "accessed_at",
    ):
        if not nonempty_string(source.get(field)):
            errors.append(f"{prefix}.source.{field} is required")

    if source.get("source_tier") not in SOURCE_TIERS:
        errors.append(f"{prefix}.source.source_tier must be one of {sorted(SOURCE_TIERS)}")
    if source.get("independence") not in SOURCE_INDEPENDENCE:
        errors.append(
            f"{prefix}.source.independence must be one of "
            f"{sorted(SOURCE_INDEPENDENCE)}"
        )

    has_url = nonempty_string(source.get("url"))
    has_ref = nonempty_string(source.get("source_ref"))
    if not (has_url or has_ref):
        errors.append(f"{prefix}.source needs url or source_ref")

    if has_url:
        parsed = urlparse(source["url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"{prefix}.source.url must be an http(s) URL")

    if "accessed_at" in source:
        parse_date(source["accessed_at"], f"{prefix}.source.accessed_at", errors)
    if source.get("published_at") is not None:
        parse_date(source["published_at"], f"{prefix}.source.published_at", errors)

    if not nonempty_string(source.get("locator")):
        warnings.append(f"{prefix}.source.locator is recommended for reproducibility")


def validate_record(
    record: Any,
    line_number: int,
    seen_ids: set[str],
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    prefix = f"line {line_number}"

    if not isinstance(record, dict):
        return [f"{prefix}: record must be a JSON object"], warnings

    record_id = record.get("id")
    if not nonempty_string(record_id):
        errors.append(f"{prefix}.id is required")
    elif record_id in seen_ids:
        errors.append(f"{prefix}.id duplicates {record_id}")
    else:
        seen_ids.add(record_id)

    if not nonempty_string(record.get("claim")):
        errors.append(f"{prefix}.claim is required")

    classification = record.get("classification")
    if classification not in CLASSIFICATIONS:
        errors.append(
            f"{prefix}.classification must be one of {sorted(CLASSIFICATIONS)}"
        )

    status = record.get("status")
    if status not in STATUSES:
        errors.append(f"{prefix}.status must be one of {sorted(STATUSES)}")

    if record.get("confidence") not in CONFIDENCE_LEVELS:
        errors.append(
            f"{prefix}.confidence must be one of {sorted(CONFIDENCE_LEVELS)}"
        )

    parse_date(record.get("as_of"), f"{prefix}.as_of", errors)

    if classification == "fact":
        if "source" not in record:
            errors.append(f"{prefix}.source is required for a fact")
        else:
            validate_source(record["source"], prefix, errors, warnings)

    if classification == "inference":
        basis_ids = record.get("basis_ids")
        if not (
            isinstance(basis_ids, list)
            and basis_ids
            and all(nonempty_string(item) for item in basis_ids)
        ):
            errors.append(f"{prefix}.basis_ids must contain at least one evidence ID")
        if not nonempty_string(record.get("reasoning")):
            errors.append(f"{prefix}.reasoning is required for an inference")
        alternatives = record.get("alternative_explanations")
        if not (
            isinstance(alternatives, list)
            and alternatives
            and all(nonempty_string(item) for item in alternatives)
        ):
            errors.append(
                f"{prefix}.alternative_explanations must contain at least one item"
            )

    if classification == "assumption":
        if record.get("scenario") not in ASSUMPTION_SCENARIOS:
            errors.append(
                f"{prefix}.scenario must be one of {sorted(ASSUMPTION_SCENARIOS)}"
            )
        if not nonempty_string(record.get("model_use")):
            errors.append(f"{prefix}.model_use is required for an assumption")
        if not nonempty_string(record.get("validation_route")):
            errors.append(
                f"{prefix}.validation_route is required for an assumption"
            )

    if classification == "unknown":
        if status not in {"open", "unverified"}:
            errors.append(f"{prefix}: an unknown must have open or unverified status")
        if record.get("priority") not in UNKNOWN_PRIORITIES:
            errors.append(
                f"{prefix}.priority must be one of {sorted(UNKNOWN_PRIORITIES)}"
            )
        if not nonempty_string(record.get("resolution_evidence")):
            errors.append(
                f"{prefix}.resolution_evidence is required for an unknown"
            )
        if not isinstance(record.get("safe_to_proceed"), bool):
            errors.append(f"{prefix}.safe_to_proceed must be true or false")

    if classification in {"assumption", "unknown"} and not nonempty_string(record.get("notes")):
        warnings.append(
            f"{prefix}.notes should explain decision impact or important limitations"
        )

    return errors, warnings


def validate_file(path: Path, strict: bool) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    records: list[tuple[int, dict[str, Any]]] = []

    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR {path}: {exc}")
        return 1

    for line_number, raw_line in enumerate(content.splitlines(), start=1):
        if not raw_line.strip():
            continue
        try:
            record = json.loads(raw_line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_number}: invalid JSON ({exc.msg})")
            continue
        record_errors, record_warnings = validate_record(
            record, line_number, seen_ids
        )
        errors.extend(record_errors)
        warnings.extend(record_warnings)
        if isinstance(record, dict):
            records.append((line_number, record))

    if not records and not errors:
        errors.append("ledger contains no records")

    all_ids = {
        record["id"]
        for _, record in records
        if nonempty_string(record.get("id"))
    }
    for line_number, record in records:
        for basis_id in record.get("basis_ids", []):
            if basis_id not in all_ids:
                errors.append(
                    f"line {line_number}.basis_ids references missing ID {basis_id}"
                )

    for warning in warnings:
        print(f"WARNING {path}: {warning}")
    for error in errors:
        print(f"ERROR {path}: {error}")

    if errors or (strict and warnings):
        if strict and warnings and not errors:
            print(f"ERROR {path}: strict mode treats warnings as failures")
        return 1

    print(f"OK {path}: {len(records)} records")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate one or more JSONL investment evidence ledgers."
    )
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat reproducibility warnings as validation failures.",
    )
    args = parser.parse_args()

    return max(validate_file(path, args.strict) for path in args.paths)


if __name__ == "__main__":
    raise SystemExit(main())
