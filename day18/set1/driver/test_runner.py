
import pytest


if __name__ == "__main__":
    exit_code = pytest.main([
        "-v",
        "--cov=src.loan_rules",
        "--cov-report=term-missing",
        "--cov-report=html"
    ])

    if exit_code == 0:
        print("\nAll tests passed successfully!")

    else:
        print("\nSome tests failed!")

    raise SystemExit(exit_code)
