
from main import Applicant, check_eligibility


# Ten sample applicants

applicants: list[Applicant] = [

    Applicant("Arun", 25, 50000, 10000, 780, "Salaried", 1),

    Applicant("Divya", 19, 40000, 5000, 750, "Salaried", 0),

    Applicant("Ezhil", 30, 30000, 15000, 620, "Salaried", 1),

    Applicant("Gokul", 28, 0, 5000, 760, "Salaried", 0),

    Applicant("Indhu", -5, 45000, 5000, 700, "Salaried", 0),

    Applicant("Bala", 35, 60000, 15000, 720, "Salaried", 2),

    Applicant("Farah", 40, 70000, 10000, 810, "Self-employed", 3),

    Applicant("Charan", 45, 80000, 20000, 680, "Self-employed", 1),

    Applicant("Hari", 32, 55000, 10000, 740, "Salaried", 1),

    Applicant("Jeeva", 50, 90000, 20000, 850, "Salaried", 2)
]


# Daily approval limit
approval_limit: int = 3
approved_count: int = 0

# Store results
results: list = []

print(f"\n{'LOAN ELIGIBILITY REPORT':^110}")
print(f"{'=' * 110}")

# Process applicants
for applicant in applicants:

    decision = check_eligibility(applicant)

    # Skip invalid records
    if decision.invalid:
        print(f"Skipping {applicant.name}: {decision.reason}")
        continue

    results.append(decision)

    # Count approved applications
    if decision.status == "Eligible":
        approved_count += 1

        if approved_count >= approval_limit:
            print(f"\nDaily approval limit of {approval_limit} reached.")
            break

# Loop else
else:
    print("\nAll applicants were processed successfully.")

# Print decision table
print(f"\n{'NAME':<12} {'STATUS':<15} {'SCORE BAND':<12} "
      f"{'INTEREST':<12} {'LOAN PRODUCT':<18} {'RATIO':<10}")

print("-" * 90)

for result in results:

    ratio: str = (
        "No EMI" if result.emi_ratio == float("inf")
        else f"{result.emi_ratio:.2f}"
    )

    print(
        f"{result.name:<12} "
        f"{result.status:<15} "
        f"{result.credit_band:<12} "
        f"{result.interest_rate:<11.2f}% "
        f"{result.loan_product:<18} "
        f"{ratio:<10}"
    )

print("-" * 90)

print(f"Total processed: {len(results)}")
print(f"Total approved: {approved_count}")
print(f"Daily approval limit: {approval_limit}")
