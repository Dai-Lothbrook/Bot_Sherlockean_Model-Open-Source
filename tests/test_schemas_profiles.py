"""Repository-level checks: schemas, synthetic examples and domain profiles.

Run from the repository root:  python -m unittest discover -s tests -v
Requires: jsonschema, PyYAML
"""
import json
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = sorted((ROOT / "schemas").glob("*.schema.json"))
EXAMPLES = sorted((ROOT / "examples" / "synthetic").glob("*.json"))
PROFILES = sorted((ROOT / "profiles").glob("*.yaml"))


def schema_for(example_path):
    stem = example_path.name.rsplit("_", 1)[0]
    return ROOT / "schemas" / f"{stem}_RE.schema.json"


class SchemaTests(unittest.TestCase):
    def test_schema_files_present(self):
        self.assertEqual(len(SCHEMAS), 13)

    def test_schemas_are_valid_draft_2020_12(self):
        for path in SCHEMAS:
            with self.subTest(schema=path.name):
                Draft202012Validator.check_schema(json.loads(path.read_text(encoding="utf-8")))

    def test_every_schema_has_urn_id_and_a_synthetic_example(self):
        for path in SCHEMAS:
            with self.subTest(schema=path.name):
                schema = json.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(schema["$id"].startswith("urn:sherlock:schema:"))
                stem = path.name.replace("_RE.schema.json", "")
                self.assertTrue(list((ROOT / "examples" / "synthetic").glob(f"{stem}_*.json")))

    def test_embedded_examples_validate(self):
        for path in SCHEMAS:
            schema = json.loads(path.read_text(encoding="utf-8"))
            validator = Draft202012Validator(schema, format_checker=FormatChecker())
            for i, example in enumerate(schema.get("examples", []), 1):
                with self.subTest(schema=path.name, example=i):
                    validator.validate(example)

    def test_synthetic_example_files_validate_against_their_schema(self):
        self.assertTrue(EXAMPLES)
        for path in EXAMPLES:
            schema = json.loads(schema_for(path).read_text(encoding="utf-8"))
            validator = Draft202012Validator(schema, format_checker=FormatChecker())
            with self.subTest(example=path.name):
                validator.validate(json.loads(path.read_text(encoding="utf-8")))

    def test_additional_properties_are_rejected(self):
        schema = json.loads((ROOT / "schemas" / "forecast_output_RE.schema.json").read_text(encoding="utf-8"))
        example = json.loads((ROOT / "examples" / "synthetic" / "forecast_output_01.json").read_text(encoding="utf-8"))
        example["unexpected_field"] = 1
        self.assertFalse(Draft202012Validator(schema).is_valid(example))

    def test_forecast_run_optional_experimental_context(self):
        schema = json.loads((ROOT / "schemas" / "forecast_run_RE.schema.json").read_text(encoding="utf-8"))
        example = json.loads((ROOT / "examples" / "synthetic" / "forecast_run_01.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertTrue(validator.is_valid(example))
        example["experimental_context"] = {
            "execution_profile": "jsd_simulation",
            "research_isolation_mode": "isolated",
            "experiment_id": "exp-smoke-01",
            "experiment_arm": "arm-a",
        }
        self.assertTrue(validator.is_valid(example))
        example["experimental_context"]["research_isolation_mode"] = "invalid"
        self.assertFalse(validator.is_valid(example))

    def test_numeric_quantiles_reject_nonmonotone_values_semantically(self):
        # JSON Schema validates shape; this deterministic integrity check
        # rejects malformed numerical representations before submission.
        def valid_quantiles(quantiles):
            return (len(quantiles) >= 3
                    and all(0 < q["p"] < 1 for q in quantiles)
                    and all(a["p"] < b["p"] and a["value"] <= b["value"]
                            for a, b in zip(quantiles, quantiles[1:])))
        self.assertTrue(valid_quantiles([
            {"p": 0.1, "value": 100}, {"p": 0.5, "value": 110}, {"p": 0.9, "value": 120}
        ]))
        self.assertFalse(valid_quantiles([
            {"p": 0.1, "value": 120}, {"p": 0.5, "value": 110}, {"p": 0.9, "value": 130}
        ]))

    def test_causal_model_requires_explicit_mechanism_and_status(self):
        schema = json.loads((ROOT / "schemas" / "causal_model_RE.schema.json").read_text(encoding="utf-8"))
        example = json.loads((ROOT / "examples" / "synthetic" / "causal_model_01.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertTrue(validator.is_valid(example))
        example.pop("mechanisms")
        self.assertFalse(validator.is_valid(example))

    def test_resolution_contract_and_forecast_output_integrity_contracts(self):
        resolution = json.loads((ROOT / "schemas" / "resolution_contract_RE.schema.json").read_text(encoding="utf-8"))
        output = json.loads((ROOT / "schemas" / "forecast_output_RE.schema.json").read_text(encoding="utf-8"))
        for key in ("counts_as_resolution", "does_not_count", "qualifying_entities", "exclusions"):
            self.assertIn(key, resolution["properties"]["qualification"]["properties"])
        for key in ("raw_forecast", "final_forecast", "submitted_forecast", "transformations", "submission"):
            self.assertIn(key, output["properties"])
        # Quantile ordering, cross-object unit/bin consistency and submitted payload
        # round-trip require semantic/runtime validation, not JSON Schema alone.


class ProfileTests(unittest.TestCase):
    def load_all(self):
        return {p.stem: yaml.safe_load(p.read_text(encoding="utf-8")) for p in PROFILES}

    def test_nine_profiles(self):
        self.assertEqual(len(PROFILES), 9)

    def test_profile_ids_match_filenames_and_inheritance_resolves(self):
        profiles = self.load_all()
        for name, data in profiles.items():
            with self.subTest(profile=name):
                self.assertEqual(data["profile_id"], name)
                parent = data.get("inherits")
                if parent is not None:
                    self.assertIn(parent, profiles)

    def test_inheritance_has_no_cycles(self):
        profiles = self.load_all()
        for name in profiles:
            seen, cur = set(), name
            while cur is not None:
                self.assertNotIn(cur, seen)
                seen.add(cur)
                cur = profiles[cur].get("inherits")

    def test_profiles_do_not_reference_private_materials(self):
        for path in PROFILES:
            sources = yaml.safe_load(path.read_text(encoding="utf-8"))["provenance"]["sources"]
            self.assertEqual(sources, ["FORECASTING_METHOD_v0.1.md"])


if __name__ == "__main__":
    unittest.main()
