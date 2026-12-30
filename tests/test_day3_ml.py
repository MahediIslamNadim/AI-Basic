"""Unit tests for Day 3 Pure-Python Machine Learning Lab."""

import importlib.util
from pathlib import Path
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
LAB_PATH = REPO_ROOT / "day-3" / "first_ml_lab.py"

spec = importlib.util.spec_from_file_location("day3_first_ml_lab", LAB_PATH)
assert spec is not None and spec.loader is not None
lab = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lab
spec.loader.exec_module(lab)


class TestMathAndActivations(unittest.TestCase):
    def test_dot_product(self) -> None:
        self.assertAlmostEqual(lab.dot_product([1.0, 2.0, 3.0], [4.0, 5.0, 6.0]), 32.0)
        with self.assertRaises(ValueError):
            lab.dot_product([1.0, 2.0], [3.0])

    def test_sigmoid_and_relu(self) -> None:
        self.assertAlmostEqual(lab.sigmoid(0.0), 0.5)
        self.assertGreater(lab.sigmoid(1000.0), 0.999999)
        self.assertLess(lab.sigmoid(-1000.0), 1e-6)
        self.assertEqual(lab.relu(-3.5), 0.0)
        self.assertEqual(lab.relu(4.2), 4.2)

    def test_mean_squared_error(self) -> None:
        self.assertAlmostEqual(lab.mean_squared_error([2.0, 4.0], [2.0, 4.0]), 0.0)
        self.assertAlmostEqual(lab.mean_squared_error([1.0, 3.0], [2.0, 5.0]), 2.5)
        with self.assertRaises(ValueError):
            lab.mean_squared_error([], [])


class TestLinearRegression(unittest.TestCase):
    def test_converges_on_exact_line(self) -> None:
        xs = [1.0, 2.0, 3.0, 4.0, 5.0]
        ys = [7.0, 9.0, 11.0, 13.0, 15.0]  # y = 2x + 5
        res = lab.train_linear_regression(xs, ys, learning_rate=0.02, epochs=2500)
        self.assertAlmostEqual(res.weight, 2.0, places=3)
        self.assertAlmostEqual(res.bias, 5.0, places=3)
        self.assertLess(res.final_mse, 1e-5)
        self.assertAlmostEqual(res.predict(10.0), 25.0, places=2)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            lab.train_linear_regression([1.0], [1.0, 2.0])
        with self.assertRaises(ValueError):
            lab.train_linear_regression([1.0], [2.0], learning_rate=-0.1)


class TestPerceptron(unittest.TestCase):
    def test_learns_and_and_or_gates(self) -> None:
        inputs = [(0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0)]
        for labels in ([0, 0, 0, 1], [0, 1, 1, 1]):
            p = lab.Perceptron(n_features=2, learning_rate=0.1)
            p.fit(inputs, labels, epochs=30)
            self.assertEqual(p.accuracy(inputs, labels), 1.0)

    def test_day3_lesson_doc_exists(self) -> None:
        lesson = (REPO_ROOT / "day-3" / "ml-from-scratch.md").read_text(
            encoding="utf-8"
        )
        for token in ("Linear Regression", "Gradient Descent", "Perceptron"):
            self.assertIn(token, lesson)


if __name__ == "__main__":
    unittest.main()
