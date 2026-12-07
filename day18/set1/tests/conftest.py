
import pytest
from dataclasses import replace

from src.loan_rules import Applicant


# Module scope fixture
@pytest.fixture(scope="module")
def module_applicant():
    return Applicant(
        name="Priya",
        age=30,
        monthly_income=60000,
        monthly_emi=20000,
        credit_score=780,
        employment_type="Salaried",
        existing_loans=1
    )


# Function scope fixture
@pytest.fixture(scope="function")
def applicant(module_applicant):
    return replace(module_applicant)
