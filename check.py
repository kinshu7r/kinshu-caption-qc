import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent


class ContractCheck(unittest.TestCase):
    def test_example(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "run.py"), str(ROOT / "example.json")],
            check=True, capture_output=True, text=True,
        )
        expected = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(json.loads(result.stdout), expected)

    def test_invalid_input(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "run.py"), str(ROOT / "invalid.json")],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Invalid input:", result.stderr)
        self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
