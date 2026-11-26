
# Insurance Premium Bands

from dataclasses import dataclass


@dataclass
class Applicant:
    name: str
    age: str
    height: str
    weight: str
    smoker: str
    policy_term: str


@dataclass
class PremiumResult:
    name: str
    status: str
    bmi: float
    bmi_category: str
    bmi_loading: float
    smoker_loading: float
    base_premium: float
    final_premium: float
    reason: str


# Calculate BMI
def calculate_bmi(height: float, weight: float) -> float:

    bmi: float = weight / (height ** 2)

    return round(bmi, 2)


# Classify BMI using nested if statements
def classify_bmi(bmi: float) -> tuple[str, float]:

    if bmi < 18.5:
        if bmi < 18.5:
            return "Underweight", 0.05

    elif bmi < 25:
        return "Normal", 0.0

    elif bmi < 30:
        return "Overweight", 0.10

    else:
        if bmi >= 30:
            return "Obese", 0.20

    return "Unknown", 0.0


# Determine base premium using match/case guards
def get_base_premium(age: int, term: int) -> float:

    match (age, term):

        case (age, 10) if 18 <= age <= 30:
            return 5000.0

        case (age, 20) if 18 <= age <= 30:
            return 8000.0

        case (age, 10) if 31 <= age <= 45:
            return 7000.0

        case (age, 20) if 31 <= age <= 45:
            return 11000.0

        case (age, 10) if 46 <= age <= 60:
            return 10000.0

        case (age, 20) if 46 <= age <= 60:
            return 15000.0

        case _:
            return 0.0


# Evaluate one applicant
def evaluate_applicant(applicant: Applicant) -> PremiumResult:

    # Type conversion
    try:
        age: int = int(applicant.age)
        height: float = float(applicant.height)
        weight: float = float(applicant.weight)
        term: int = int(applicant.policy_term)

    except ValueError as error:
        return PremiumResult(
            applicant.name, "Invalid", 0.0, "N/A",
            0.0, 0.0, 0.0, 0.0,
            f"Type conversion error: {error}"
        )

    smoker: str = applicant.smoker.strip().lower()

    # Empty and invalid input validation
    if height <= 0 or weight <= 0:
        return PremiumResult(
            applicant.name, "Invalid", 0.0, "N/A",
            0.0, 0.0, 0.0, 0.0,
            "Height and weight must be positive"
        )

    if smoker not in ("yes", "no"):
        return PremiumResult(
            applicant.name, "Invalid", 0.0, "N/A",
            0.0, 0.0, 0.0, 0.0,
            "Invalid smoker status"
        )

    # BMI calculation
    bmi: float = calculate_bmi(height, weight)

    bmi_category: str
    bmi_loading: float

    bmi_category, bmi_loading = classify_bmi(bmi)

    # Smoker loading
    smoker_loading: float = 0.15 if smoker == "yes" else 0.0

    # Eligibility conditions
    eligible: bool = (
        (18 <= age <= 60)
        and (bmi < 40)
        and (term in (10, 20))
    )

    # Base premium
    base_premium: float = get_base_premium(age, term)

    # Final eligibility decision
    if eligible and base_premium > 0:

        # Arithmetic: calculate combined loading
        total_loading: float = bmi_loading + smoker_loading

        final_premium: float = (
            base_premium * (1 + total_loading)
        )

        status: str = "Eligible"
        reason: str = "All conditions satisfied"

    else:
        final_premium = 0.0
        status = "Not Eligible"

        if age < 18 or age > 65:
            reason = "Age outside eligibility range"

        elif bmi >= 40:
            reason = "BMI exceeds eligibility limit"

        else:
            reason = "Invalid policy term or premium band"

    return PremiumResult(
        applicant.name,
        status,
        bmi,
        bmi_category,
        bmi_loading * 100,
        smoker_loading * 100,
        base_premium,
        final_premium,
        reason
    )
