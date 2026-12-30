"""Day 3 Lab: Pure-Python Linear Regression (Gradient Descent) and Perceptron Neuron.

Zero external dependencies — designed so beginners can run and inspect every
step of how a machine learning model computes loss and updates weights.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import math
from typing import List, Sequence, Tuple


def dot_product(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Compute the dot product of two equal-length numeric vectors."""
    if len(vec_a) != len(vec_b):
        raise ValueError(
            f"Vector lengths must match ({len(vec_a)} != {len(vec_b)})."
        )
    return sum(a * b for a, b in zip(vec_a, vec_b))


def sigmoid(z: float) -> float:
    """Numerically stable sigmoid activation function."""
    if z >= 0:
        exp_neg = math.exp(-z)
        return 1.0 / (1.0 + exp_neg)
    exp_pos = math.exp(z)
    return exp_pos / (1.0 + exp_pos)


def relu(z: float) -> float:
    """Rectified Linear Unit activation function."""
    return z if z > 0.0 else 0.0


def mean_squared_error(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    """Compute Mean Squared Error (MSE) between target and predicted values."""
    if not y_true or len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must be non-empty and equal length.")
    return sum((yt - yp) ** 2 for yt, yp in zip(y_true, y_pred)) / len(y_true)


@dataclass(frozen=True)
class LinearRegressionResult:
    """Learned parameters and training loss for y = weight * x + bias."""

    weight: float
    bias: float
    final_mse: float
    epochs: int

    def predict(self, x: float) -> float:
        return self.weight * x + self.bias


def train_linear_regression(
    xs: Sequence[float],
    ys: Sequence[float],
    learning_rate: float = 0.01,
    epochs: int = 2000,
) -> LinearRegressionResult:
    """Fit y = w*x + b using batch gradient descent on Mean Squared Error."""
    if not xs or len(xs) != len(ys):
        raise ValueError("xs and ys must be non-empty and equal length.")
    if learning_rate <= 0:
        raise ValueError("learning_rate must be positive.")
    if epochs <= 0:
        raise ValueError("epochs must be positive.")

    n = float(len(xs))
    w = 0.0
    b = 0.0

    for _ in range(epochs):
        preds = [w * x + b for x in xs]
        dw = (-2.0 / n) * sum(x * (y - p) for x, y, p in zip(xs, ys, preds))
        db = (-2.0 / n) * sum(y - p for y, p in zip(ys, preds))
        w -= learning_rate * dw
        b -= learning_rate * db

    final_preds = [w * x + b for x in xs]
    final_mse = mean_squared_error(ys, final_preds)
    return LinearRegressionResult(weight=w, bias=b, final_mse=final_mse, epochs=epochs)


class Perceptron:
    """Single artificial neuron trained with the classic Perceptron learning rule."""

    def __init__(self, n_features: int, learning_rate: float = 0.1) -> None:
        if n_features <= 0:
            raise ValueError("n_features must be positive.")
        if learning_rate <= 0:
            raise ValueError("learning_rate must be positive.")
        self.weights: List[float] = [0.0] * n_features
        self.bias: float = 0.0
        self.learning_rate: float = learning_rate

    def predict(self, features: Sequence[float]) -> int:
        z = dot_product(self.weights, features) + self.bias
        return 1 if z >= 0.0 else 0

    def fit(
        self,
        samples: Sequence[Sequence[float]],
        labels: Sequence[int],
        epochs: int = 25,
    ) -> int:
        """Train until convergence or `epochs`; returns epochs executed."""
        if not samples or len(samples) != len(labels):
            raise ValueError("samples and labels must be non-empty and equal length.")
        for epoch in range(1, epochs + 1):
            errors = 0
            for x, target in zip(samples, labels):
                pred = self.predict(x)
                err = target - pred
                if err != 0:
                    errors += 1
                    for i, xi in enumerate(x):
                        self.weights[i] += self.learning_rate * err * xi
                    self.bias += self.learning_rate * err
            if errors == 0:
                return epoch
        return epochs

    def accuracy(
        self, samples: Sequence[Sequence[float]], labels: Sequence[int]
    ) -> float:
        if not samples or len(samples) != len(labels):
            raise ValueError("samples and labels must be non-empty and equal length.")
        correct = sum(
            1 for x, y in zip(samples, labels) if self.predict(x) == y
        )
        return correct / len(labels)


def run_demo() -> None:
    """Run Linear Regression and Perceptron AND/OR demonstrations."""
    print("=== 1. Linear Regression (Study Hours -> Score) ===")
    hours = [1.0, 2.0, 3.0, 4.0, 5.0]
    scores = [25.0, 40.0, 55.0, 70.0, 85.0]  # true: y = 15x + 10
    model = train_linear_regression(hours, scores, learning_rate=0.02, epochs=2000)
    print(
        f"Learned: y = {model.weight:.3f}x + {model.bias:.3f} "
        f"(MSE={model.final_mse:.6f})"
    )
    print(f"Predicted score for 6.0 hours: {model.predict(6.0):.2f}")

    print("\n=== 2. Single Neuron (Perceptron) Learning AND / OR Gates ===")
    gate_inputs: Tuple[Tuple[float, float], ...] = (
        (0.0, 0.0),
        (0.0, 1.0),
        (1.0, 0.0),
        (1.0, 1.0),
    )
    for name, labels in (("AND", [0, 0, 0, 1]), ("OR", [0, 1, 1, 1])):
        neuron = Perceptron(n_features=2, learning_rate=0.1)
        used_epochs = neuron.fit(gate_inputs, labels, epochs=30)
        acc = neuron.accuracy(gate_inputs, labels) * 100.0
        print(
            f"{name} gate -> converged in {used_epochs} epochs | "
            f"weights={[round(w, 2) for w in neuron.weights]}, bias={neuron.bias:.2f} | "
            f"accuracy={acc:.0f}%"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Day 3 Pure-Python Machine Learning Lab (Linear Regression & Perceptron)."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run Linear Regression and Perceptron AND/OR demonstrations.",
    )
    args = parser.parse_args()
    if args.demo:
        run_demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
