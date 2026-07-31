from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = (
    ROOT
    / ".agents"
    / "skills"
    / "investment-research-core"
    / "scripts"
    / "validate_evidence.py"
)


class EvidenceValidatorTests(unittest.TestCase):
    def run_validator(self, records: list[dict]) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / "ledger.jsonl"
            ledger.write_text(
                "\n".join(json.dumps(record, ensure_ascii=False) for record in records)
                + "\n",
                encoding="utf-8",
            )
            return subprocess.run(
                [sys.executable, str(VALIDATOR), str(ledger), "--strict"],
                text=True,
                capture_output=True,
                check=False,
            )

    def test_valid_fact_and_inference(self) -> None:
        records = [
            {
                "id": "E-001",
                "claim": "The filing reports revenue of 10.",
                "classification": "fact",
                "status": "supported",
                "confidence": "high",
                "as_of": "2026-06-30",
                "source": {
                    "title": "Interim report",
                    "publisher": "Example issuer",
                    "source_tier": "S1",
                    "independence": "company",
                    "url": "https://example.com/report",
                    "accessed_at": "2026-07-31",
                    "locator": "page 8",
                },
            },
            {
                "id": "E-002",
                "claim": "Reported growth may not be durable.",
                "classification": "inference",
                "status": "partially_supported",
                "confidence": "low",
                "as_of": "2026-07-31",
                "basis_ids": ["E-001"],
                "reasoning": "The reported result is only one period.",
                "alternative_explanations": [
                    "The issuer may have evidence from earlier periods."
                ],
            },
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK", result.stdout)

    def test_fact_without_source_fails(self) -> None:
        records = [
            {
                "id": "E-001",
                "claim": "Unsupported fact.",
                "classification": "fact",
                "status": "supported",
                "confidence": "high",
                "as_of": "2026-07-31",
            }
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 1)
        self.assertIn("source is required for a fact", result.stdout)

    def test_fact_without_independence_fails(self) -> None:
        records = [
            {
                "id": "E-001",
                "claim": "A company-reported figure.",
                "classification": "fact",
                "status": "supported",
                "confidence": "medium",
                "as_of": "2026-07-31",
                "source": {
                    "title": "Management report",
                    "publisher": "Example company",
                    "source_tier": "S2",
                    "source_ref": "DR-001",
                    "accessed_at": "2026-07-31",
                    "locator": "page 1",
                },
            }
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 1)
        self.assertIn("source.independence is required", result.stdout)

    def test_missing_basis_id_fails(self) -> None:
        records = [
            {
                "id": "E-002",
                "claim": "Inference with a missing basis.",
                "classification": "inference",
                "status": "unverified",
                "confidence": "low",
                "as_of": "2026-07-31",
                "basis_ids": ["E-404"],
                "reasoning": "This conclusion relies on missing evidence.",
                "alternative_explanations": ["The evidence may exist outside the ledger."],
            }
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 1)
        self.assertIn("references missing ID E-404", result.stdout)

    def test_assumption_without_model_semantics_fails(self) -> None:
        records = [
            {
                "id": "E-003",
                "claim": "Revenue grows 40%.",
                "classification": "assumption",
                "status": "unverified",
                "confidence": "low",
                "as_of": "2026-07-31",
                "notes": "Used only for a scenario.",
            }
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 1)
        self.assertIn("scenario must be one of", result.stdout)
        self.assertIn("model_use is required", result.stdout)
        self.assertIn("validation_route is required", result.stdout)

    def test_unknown_without_decision_metadata_fails(self) -> None:
        records = [
            {
                "id": "E-003",
                "claim": "The customer concentration is unknown.",
                "classification": "unknown",
                "status": "open",
                "confidence": "low",
                "as_of": "2026-07-31",
                "notes": "This could change the decision.",
            }
        ]

        result = self.run_validator(records)

        self.assertEqual(result.returncode, 1)
        self.assertIn("priority must be one of", result.stdout)
        self.assertIn("resolution_evidence is required", result.stdout)
        self.assertIn("safe_to_proceed must be true or false", result.stdout)


if __name__ == "__main__":
    unittest.main()
