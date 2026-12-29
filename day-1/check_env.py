"""Day 1 environment verification script for AI-Basic."""

from importlib.metadata import PackageNotFoundError, version
import platform
import sys


def get_environment_status() -> dict[str, str]:
    """Return Python version and installation status of core AI libraries."""
    status: dict[str, str] = {
        "python": platform.python_version(),
        "executable": sys.executable,
    }
    for pkg in ("pip", "numpy", "pandas"):
        try:
            status[pkg] = version(pkg)
        except PackageNotFoundError:
            status[pkg] = "not installed"
    return status


def main() -> None:
    print("Hello AI")
    status = get_environment_status()
    print(f"Python : {status['python']}")
    print(f"pip    : {status['pip']}")
    print(f"NumPy  : {status['numpy']}")
    print(f"Pandas : {status['pandas']}")


if __name__ == "__main__":
    main()
