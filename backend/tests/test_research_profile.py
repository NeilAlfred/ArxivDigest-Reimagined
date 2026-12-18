import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from research_profile import apply_profile


class ProfileTest(unittest.TestCase):
    def test_example_preserves_existing_fields(self):
        path = Path(__file__).resolve().parents[2] / "examples/research.json"
        example = json.loads(path.read_text())
        field = {"name": "systems_evidence", "description": "local"}
        config = {"stage3": {"threshold": 0.8, "custom_fields": [field]}}
        apply_profile(config, path)
        apply_profile(config, path)
        self.assertEqual(config["user_prompt"], example["prompt"])
        self.assertEqual(config["stage3"]["threshold"], 0.8)
        fields = config["stage3"]["custom_fields"]
        self.assertEqual(fields[0]["description"], "local")
        self.assertEqual(len(fields), len(example["fields"]))

    def test_empty_prompt(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.json"
            path.write_text('{"prompt":" "}')
            with self.assertRaises(ValueError):
                apply_profile({}, path)
