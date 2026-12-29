"""Day 2 runnable Python, NumPy, and Pandas practice exercises for AI-Basic."""

from collections.abc import Iterable
import numpy as np
import pandas as pd


def evaluate_marks(marks: Iterable[float], pass_mark: float = 50.0) -> list[tuple[float, str]]:
    """Classify each mark as 'Pass' or 'Fail' against pass_mark."""
    return [(m, "Pass" if m >= pass_mark else "Fail") for m in marks]


def summarize_numbers(values: Iterable[float]) -> dict[str, float]:
    """Compute sum, mean, and max of a non-empty numeric sequence using NumPy."""
    arr = np.asarray(list(values), dtype=float)
    if arr.size == 0:
        raise ValueError("values must contain at least one number.")
    return {
        "sum": float(arr.sum()),
        "mean": float(arr.mean()),
        "max": float(arr.max()),
    }


def analyze_students(
    data: dict[str, list],
    pass_mark: float = 50.0,
) -> tuple[pd.DataFrame, pd.DataFrame, float]:
    """Build a student DataFrame, filter passing students, and return average marks."""
    df = pd.DataFrame(data)
    if "marks" not in df.columns:
        raise ValueError("Input data must include a 'marks' column.")
    passed = df[df["marks"] >= pass_mark].copy()
    average = float(df["marks"].mean()) if not df.empty else 0.0
    return df, passed, average


def main() -> None:
    # 1. Core Python list + loop + if/else
    sample_marks = [40, 65, 80, 30, 90]
    print("Pass/Fail Evaluation:")
    for mark, status in evaluate_marks(sample_marks):
        print(f"  {mark} -> {status}")

    # 2. NumPy numerical summary
    numbers = [10, 20, 30, 40, 50]
    stats = summarize_numbers(numbers)
    print("\nNumPy Summary:")
    print(f"  Array: {np.array(numbers)}")
    print(f"  Sum  : {stats['sum']:g}")
    print(f"  Mean : {stats['mean']:.1f}")
    print(f"  Max  : {stats['max']:g}")

    # 3. Pandas DataFrame analysis
    student_data = {
        "name": ["Nadim", "Rahim", "Karim", "Sohan"],
        "marks": [85, 45, 60, 90],
    }
    df, passed, avg_marks = analyze_students(student_data)
    print("\nFull Student Data:")
    print(df.to_string(index=False))
    print("\nPassed Students:")
    print(passed.to_string(index=False))
    print(f"\nAverage Marks: {avg_marks:.2f}")


if __name__ == "__main__":
    main()
