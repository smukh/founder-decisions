"""Run with python3 -m unittest discover -s tests."""
import csv
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scripts import benchmark


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "run"
        benchmark.export(self.folder)
        self.sheet = self.folder / "review.csv"

    def test_paired_prompts(self):
        a, b = [json.loads((self.folder / (mode + ".json")).read_text(encoding="utf-8"))
                for mode in benchmark.MODES]
        self.assertEqual(len(a), 17)
        self.assertEqual(set(a), set(b))
        for key, case in zip(a, benchmark.CORE):
            self.assertTrue(a[key].startswith(case["prompt"]))
            self.assertTrue(b[key].endswith(a[key]))
            self.assertIn("name: " + case["skill"] + "\n", b[key])
            for check in case["checks"]:
                self.assertNotIn(check, b[key])
        with self.assertRaises(FileExistsError):
            benchmark.export(self.folder)

    def test_scoring_and_invalid_reviews(self):
        with self.assertRaises(ValueError):
            benchmark.summarize(self.sheet)
        with self.sheet.open(newline="", encoding="utf-8") as stream:
            header, *rows = list(csv.reader(stream))
        for row in rows:
            row[3:] = ["1", "1", "1", "1", "0", "Test observation"]
        rows[0][7] = "1"

        def save(entries):
            with self.sheet.open("w", newline="", encoding="utf-8") as stream:
                csv.writer(stream).writerows([header, *entries])

        save(rows[::-1])
        results = io.StringIO()
        with redirect_stdout(results):
            benchmark.summarize(self.sheet)
        self.assertIn("unaided: 64/68", results.getvalue())
        self.assertIn("guided: 68/68", results.getvalue())
        for invalid in [rows[:-1], rows + rows[:1]]:
            save(invalid)
            with self.assertRaises(ValueError):
                benchmark.summarize(self.sheet)
