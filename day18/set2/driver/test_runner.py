
import pytest


if __name__ == "__main__":

    exit_code = pytest.main([
        "-v",
        "--cov=src.booking_service",
        "--cov-report=term-missing",
        "--cov-report=html"
    ])

    if exit_code == 0:
        print("\nAll booking tests passed!")

    else:
        print("\nSome booking tests failed!")

    raise SystemExit(exit_code)
