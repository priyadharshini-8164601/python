
import os
import pytest

from dataclasses import replace

from src.loan_rules import (
    Applicant,
    is_eligible,
    get_credit_band,
    validate_applicant
)


# =====================================
# 1. BASIC ELIGIBILITY TESTS
# =====================================

@pytest.mark.smoke
def test_valid_applicant_is_eligible(applicant):
    assert is_eligible(applicant) is True


@pytest.mark.regression
def test_underage_applicant_is_not_eligible(applicant):
    applicant.age = 18

    assert is_eligible(applicant) is False


@pytest.mark.regression
def test_age_above_60_is_not_eligible(applicant):
    applicant.age = 61

    assert is_eligible(applicant) is False


# =====================================
# 2. AGE BOUNDARY TESTS
# =====================================

@pytest.mark.parametrize(
    "age, expected",
    [
        (20, False),
        (21, True),
        (30, True),
        (60, True),
        (61, False)
    ]
)
def test_age_boundaries(applicant, age, expected):
    applicant.age = age

    assert is_eligible(applicant) == expected


# =====================================
# 3. INCOME AND EMI TESTS
# =====================================

@pytest.mark.parametrize(
    "income, emi, expected",
    [
        (60000, 20000, True),
        (50000, 20000, False),
        (30000, 10000, True),
        (29999, 10000, False),
        (50000, 0, True)
    ]
)
def test_income_emi_ratio(applicant, income, emi, expected):
    applicant.monthly_income = income
    applicant.monthly_emi = emi

    assert is_eligible(applicant) == expected


# =====================================
# 4. CREDIT SCORE BAND TESTS
# =====================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (900, ("Excellent", 8.5, "Premium")),
        (800, ("Excellent", 8.5, "Premium")),
        (750, ("Excellent", 8.5, "Premium")),
        (749, ("Good", 9.5, "Standard")),
        (700, ("Good", 9.5, "Standard")),
        (699, ("Fair", 11.0, "Basic")),
        (650, ("Fair", 11.0, "Basic")),
        (649, ("Poor", None, None)),
        (300, ("Poor", None, None))
    ]
)
def test_credit_score_bands(score, expected):
    assert get_credit_band(score) == expected


@pytest.mark.regression
def test_low_credit_score_is_not_eligible(applicant):
    applicant.credit_score = 600

    assert is_eligible(applicant) is False


# =====================================
# 5. EMPLOYMENT TESTS
# =====================================

@pytest.mark.parametrize(
    "employment, expected",
    [
        ("Salaried", True),
        ("Self-employed", True),
        ("Unemployed", False),
        ("Student", False)
    ]
)
def test_employment_type(applicant, employment, expected):
    applicant.employment_type = employment

    assert is_eligible(applicant) == expected


# =====================================
# 6. EXISTING LOANS TESTS
# =====================================

@pytest.mark.parametrize(
    "loans, expected",
    [
        (0, True),
        (1, True),
        (2, True),
        (3, False)
    ]
)
def test_existing_loans(applicant, loans, expected):
    applicant.existing_loans = loans

    assert is_eligible(applicant) == expected


# =====================================
# 7. INVALID INPUT TESTS
# =====================================

@pytest.mark.parametrize(
    "field, value, message",
    [
        ("age", -1, "Age cannot be negative"),
        ("monthly_income", 0, "Monthly income must be positive"),
        ("monthly_emi", -100, "EMI cannot be negative"),
        ("credit_score", 950, "Credit score must be between 300 and 900"),
        ("existing_loans", -1, "Existing loans cannot be negative")
    ]
)
def test_invalid_applicant_inputs(applicant, field, value, message):
    setattr(applicant, field, value)

    with pytest.raises(ValueError, match=message):
        validate_applicant(applicant)


def test_invalid_credit_score_band():
    with pytest.raises(ValueError, match="Invalid credit score"):
        get_credit_band(950)


# =====================================
# 8. OVERALL ELIGIBILITY TESTS
# =====================================

@pytest.mark.smoke
def test_all_rules_satisfied(applicant):
    assert is_eligible(applicant) is True


@pytest.mark.regression
def test_one_failed_rule_makes_applicant_ineligible(applicant):
    applicant.existing_loans = 3

    assert is_eligible(applicant) is False


# =====================================
# 9. CONDITIONAL SKIP TEST
# =====================================

@pytest.mark.skipif(
    os.getenv("RUN_EXTENDED_TESTS") != "1",
    reason="Extended loan tests are disabled"
)
def test_extended_loan_validation(applicant):
    applicant.age = 21
    applicant.monthly_income = 90000
    applicant.monthly_emi = 30000

    assert is_eligible(applicant) is True
