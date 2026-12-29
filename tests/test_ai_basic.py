"""Unit tests for AI-Basic runnable Day 1 and Day 2 scripts."""

import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


check_env = _load_module("check_env", "day-1/check_env.py")
day2_practice = _load_module("day2_practice", "day-2/day2_practice.py")


class TestDay1Env(unittest.TestCase):
    def test_environment_status_contains_python(self) -> None:
        status = check_env.get_environment_status()
        self.assertIn("python", status)
        self.assertTrue(len(status["python"]) > 0)
        for key in ("pip", "numpy", "pandas"):
            self.assertIn(key, status)


class TestDay2Practice(unittest.TestCase):
    def test_evaluate_marks(self) -> None:
        result = day2_practice.evaluate_marks([40, 50, 85])
        self.assertEqual(result, [(40, "Fail"), (50, "Pass"), (85, "Pass")])

    def test_summarize_numbers(self) -> None:
        stats = day2_practice.summarize_numbers([10, 20, 30, 40, 50])
        self.assertAlmostEqual(stats["sum"], 150.0)
        self.assertAlmostEqual(stats["mean"], 30.0)
        self.assertAlmostEqual(stats["max"], 50.0)

    def test_summarize_numbers_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            day2_practice.summarize_numbers([])

    def test_analyze_students(self) -> None:
        data = {
            "name": ["Nadim", "Rahim", "Karim", "Sohan"],
            "marks": [85, 45, 60, 90],
        }
        df, passed, avg = day2_practice.analyze_students(data)
        self.assertEqual(len(df), 4)
        self.assertEqual(list(passed["name"]), ["Nadim", "Karim", "Sohan"])
        self.assertAlmostEqual(avg, 70.0)

    def test_analyze_students_missing_marks_raises(self) -> None:
        with self.assertRaises(ValueError):
            day2_practice.analyze_students({"name": ["Nadim"]})


if __name__ == "__main__":
    unittest.main()
