
from dataclasses import dataclass


# Applicant details
@dataclass
class Applicant:
    name: str
    age: int
    income: float
    emi: float
    credit_score: int
    employment: str
    existing_loans: int


# Store the final decision
@dataclass
class Decision:
    name: str
    status: str
    reason: str
    credit_band: str
    interest_rate: float
    loan_product: str
    emi_ratio: float
    invalid: bool = False


# Credit score classification using match/case
def get_credit_details(score: int) -> tuple[str, float, str]:

    match score:
        case score if score >= 750:
            return "Excellent", 8.5, "Premium Loan"

        case score if score >= 700:
            return "Good", 9.5, "Standard Loan"

        case score if score >= 650:
            return "Fair", 11.0, "Basic Loan"

        case _:
            return "Poor", 0.0, "Not Offered"


# Main eligibility checking function
def check_eligibility(applicant: Applicant) -> Decision:

    name: str = applicant.name
    age: int = applicant.age
    income: float = applicant.income
    emi: float = applicant.emi
    score: int = applicant.credit_score
    employment: str = applicant.employment.lower()
    loans: int = applicant.existing_loans

    # Edge case validation
    if age < 0:
        return Decision(name, "Invalid", "Negative age",
                        "N/A", 0.0, "N/A", 0.0, True)

    if income <= 0:
        return Decision(name, "Invalid", "Income must be positive",
                        "N/A", 0.0, "N/A", 0.0, True)

    if emi < 0:
        return Decision(name, "Invalid", "Negative EMI",
                        "N/A", 0.0, "N/A", 0.0, True)

    if score < 300 or score > 900:
        return Decision(name, "Invalid", "Score out of range",
                        "N/A", 0.0, "N/A", 0.0, True)

    if loans < 0:
        return Decision(name, "Invalid", "Negative loan count",
                        "N/A", 0.0, "N/A", 0.0, True)

    # Calculate income-to-EMI ratio
    emi_ratio: float = float("inf") if emi == 0 else income / emi

    # Credit score details
    credit_band: str
    interest_rate: float
    loan_product: str

    credit_band, interest_rate, loan_product = get_credit_details(score)

    # Store rejection reasons
    reasons: list[str] = []

    # Rule 1: Age eligibility
    if age < 21 or age > 60:
        reasons.append("Age must be between 21 and 60")

    # Rule 2: Income-to-EMI ratio
    if emi_ratio < 3:
        reasons.append("Income-to-EMI ratio is below 3")

    # Rule 3: Credit score
    if score < 650:
        reasons.append("Credit score is too low")

    # Rule 4: Employment type
    if employment == "salaried":
        pass
    elif employment == "self-employed":
        pass
    else:
        reasons.append("Invalid employment type")

    # Rule 5: Existing loan limit
    if loans > 2:
        reasons.append("Existing loans exceed the limit")

    # Rule 6: Final decision using nested conditions
    if len(reasons) == 0:
        if age >= 21 and age <= 60:
            if emi_ratio >= 3 and score >= 650:
                if loans <= 2:
                    status: str = "Eligible"
                    reason: str = "All conditions satisfied"
                else:
                    status = "Not Eligible"
                    reason = "Too many existing loans"
            else:
                status = "Not Eligible"
                reason = "Financial criteria not satisfied"
        else:
            status = "Not Eligible"
            reason = "Age criteria not satisfied"
    else:
        status = "Not Eligible"
        reason = "; ".join(reasons)

    return Decision(
        name, status, reason,
        credit_band, interest_rate,
        loan_product, emi_ratio
    )
