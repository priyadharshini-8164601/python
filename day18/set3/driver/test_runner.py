
import pytest


if __name__ == "__main__":

    exit_code = pytest.main([
        "-v",
        "--cov=src.discount_service",
        "--cov-report=term-missing",
        "--cov-report=html"
    ])

    if exit_code == 0:
        print("\nAll discount tests passed successfully!")

    else:
        print("\nSome tests failed!")

    raise SystemExit(exit_code)
