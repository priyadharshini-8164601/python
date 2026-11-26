
from main import Applicant, evaluate_applicant


# Eight sample applicants
applicants: list[Applicant] = [

    Applicant("Anu", "25", "1.65", "60", "no", "10"),

    Applicant("Bala", "35", "1.70", "78", "yes", "20"),

    Applicant("Charu", "29", "1.60", "80", "no", "10"),

    Applicant("Deepa", "48", "1.58", "55", "no", "10"),

    Applicant("Ezhil", "52", "1.75", "85", "yes", "20"),

    Applicant("Farah", "41", "1.62", "48", "no", "10"),

    Applicant("Gokul", "60", "1.80", "90", "yes", "10"),

    Applicant("Hari", "70", "1.75", "75", "no", "20")
]


# Process all eight applicants and display results
results: list = []

print(f"\n{'INSURANCE PREMIUM REPORT':^110}")
print(f"{'=' * 110}")

for applicant in applicants:

    result = evaluate_applicant(applicant)

    results.append(result)

    print(
        f"{result.name:<10}"
        f"{result.status:<15}"
        f"{result.bmi:<10.2f}"
        f"{result.bmi_category:<15}"
        f"{result.bmi_loading:<12.2f}"
        f"{result.smoker_loading:<12.2f}"
        f"{result.base_premium:<15.2f}"
        f"{result.final_premium:<15.2f}"
    )

    if result.status != "Eligible":
        print(f"Reason: {result.reason}")

print(f"{'=' * 110}")


# Batch validation mode
print(f"\n{'BATCH VALIDATION':^45}")
print(f"{'=' * 45}")

for applicant in applicants:

    result = evaluate_applicant(applicant)

    print(f"Validating {applicant.name}: {result.status}")

    # Stop when an ineligible applicant is found
    if result.status != "Eligible":
        print(f"Ineligible applicant found: {applicant.name}")
        print(f"Batch processing stopped.")
        break

else:
    print(f"All applicants are valid. Batch completed successfully.")


# Demonstrate loop-else when all applicants are eligible
print(f"\n{'ALL-VALID BATCH TEST':^45}")

for applicant in applicants[:7]:

    result = evaluate_applicant(applicant)

    if result.status != "Eligible":
        print(f"Invalid applicant found: {applicant.name}")
        break

else:
    print(f"All seven applicants passed batch validation.")


# Type conversion error demonstrations
print(f"\n{'TYPE CONVERSION TESTS':^45}")

test_values: list[str] = ["abc", ""]

for value in test_values:

    try:
        age: int = int(value)
        print(f"Converted value: {age}")

    except ValueError as error:
        print(f"Input {value!r} caused ValueError: {error}")
