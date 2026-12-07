
from dataclasses import dataclass


@dataclass
class Applicant:
    name: str
    age: int
    monthly_income: float
    monthly_emi: float
    credit_score: int
    employment_type: str
    existing_loans: int


def validate_applicant(applicant):
    if applicant.age < 0:
        raise ValueError("Age cannot be negative")

    if applicant.monthly_income <= 0:
        raise ValueError("Monthly income must be positive")

    if applicant.monthly_emi < 0:
        raise ValueError("EMI cannot be negative")

    if not 300 <= applicant.credit_score <= 900:
        raise ValueError("Credit score must be between 300 and 900")

    if applicant.existing_loans < 0:
        raise ValueError("Existing loans cannot be negative")


def get_credit_band(score):
    if not 300 <= score <= 900:
        raise ValueError("Invalid credit score")

    if score >= 750:
        return "Excellent", 8.5, "Premium"

    elif score >= 700:
        return "Good", 9.5, "Standard"

    elif score >= 650:
        return "Fair", 11.0, "Basic"

    else:
        return "Poor", None, None


def is_eligible(applicant):
    validate_applicant(applicant)

    # Rule 1: Age
    age_valid = 21 <= applicant.age <= 60

    # Rule 2: Income to EMI ratio
    if applicant.monthly_emi == 0:
        ratio = float("inf")
    else:
        ratio = applicant.monthly_income / applicant.monthly_emi

    income_valid = ratio >= 3

    # Rule 3: Credit score
    credit_valid = applicant.credit_score >= 650

    # Rule 4: Employment type
    employment_valid = applicant.employment_type in [
        "Salaried",
        "Self-employed"
    ]

    # Rule 5: Existing loans
    loans_valid = applicant.existing_loans <= 2

    # Rule 6: Overall eligibility
    return all([
        age_valid,
        income_valid,
        credit_valid,
        employment_valid,
        loans_valid
    ])
