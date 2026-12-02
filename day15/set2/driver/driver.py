
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.app import (
    early_bird,
    sibling,
    scholarship,
    discount_rules,
    apply_discounts,
    show_discount_steps,
    students,
    get_eligible_students,
    get_eligible_students_refactored,
    get_total_fees,
    get_total_fees_refactored,
    Student,
    student_data,
    student_objects,
    sorted_students,
    student_details,
    execute_operation,
    create_lambdas_wrong,
    create_lambdas_correct
)


print("=" * 50)
print("          FEE AND DISCOUNT ENGINE")
print("=" * 50)


# Task 1: Callable class

print("\n1. DISCOUNT RULES")

fee = 50000

print("Original Fee: Rs.", fee)
print("Early Bird:", early_bird(fee))
print("Sibling:", sibling(fee))
print("Scholarship:", scholarship(fee))


# Task 2: Chaining discounts

print("\n2. CHAINING DISCOUNTS")

final_fee = apply_discounts(fee, discount_rules)

print("Discount application order:")

show_discount_steps(fee, discount_rules)

print(f"Final Fee: Rs.{final_fee:.2f}")


# Task 3: Procedural vs functional programming

print("\n3. PROCEDURAL VS REFACTORED")

original_eligible = get_eligible_students(students)

refactored_eligible = get_eligible_students_refactored(students)

print("Original eligible students:", original_eligible)
print("Refactored eligible students:", refactored_eligible)

original_total = get_total_fees(students)

refactored_total = get_total_fees_refactored(students)

print("Original total fees:", original_total)
print("Refactored total fees:", refactored_total)


# Task 4: Callable references and bound methods

print("\n4. CALLABLE REFERENCES")

print("Students created using constructor reference:")

for student in student_objects:
    print(student.get_details())

print("\nStudents sorted by fee:")

for student in sorted_students:
    print(student.get_details())

print("\nStudent details using map():")

for detail in student_details:
    print(detail)

print("\nDictionary dispatch operations:")

print("Calculate:", execute_operation("calculate", 10000))
print("Add:", execute_operation("add", 10000))
print("Reduce:", execute_operation("reduce", 10000))


# Task 5: Closure late binding

print("\n5. CLOSURE LATE-BINDING")

wrong_functions = create_lambdas_wrong()
correct_functions = create_lambdas_correct()

print("Wrong output:",
      [func() for func in wrong_functions])

print("Correct output:",
      [func() for func in correct_functions])


# Unit test style assertions

print("\n6. TEST CASES")

assert early_bird(1000) == 900
assert sibling(1000) == 950
assert scholarship(1000) == 800

assert final_fee == 34200

assert original_eligible == refactored_eligible
assert original_total == refactored_total

assert original_total == 195000

assert execute_operation("calculate", 10000) == 10000
assert execute_operation("add", 10000) == 11000
assert execute_operation("reduce", 10000) == 9000

assert [func() for func in wrong_functions] == [2, 2, 2]
assert [func() for func in correct_functions] == [0, 1, 2]

print("All test cases passed!")

print("\n" + "=" * 50)
print("          PROGRAM COMPLETED")
print("=" * 50)
