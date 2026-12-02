
from functools import reduce


# Task 1: Callable class for discount rules

class DiscountRule:

    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage

    def __call__(self, amount):
        discount = amount * self.percentage / 100
        return amount - discount


# Configure three discount rules
early_bird = DiscountRule("Early Bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 20)


# Task 2: Chain discounts using reduce()

discount_rules = [
    early_bird,
    sibling,
    scholarship
]


def apply_discounts(fee, rules):
    return reduce(
        lambda amount, rule: rule(amount),
        rules,
        fee
    )


def show_discount_steps(fee, rules):
    amount = fee

    for rule in rules:
        amount = rule(amount)
        print(f"{rule.name} discount applied: Rs.{amount:.2f}")

    return amount


# Task 3: Procedural function

students = [
    {"name": "Arun", "fee": 50000, "attendance": 90},
    {"name": "Bala", "fee": 45000, "attendance": 75},
    {"name": "Charan", "fee": 60000, "attendance": 95},
    {"name": "Divya", "fee": 40000, "attendance": 85},
    {"name": "Ezhil", "fee": 55000, "attendance": 60}
]


# Original procedural implementation

def get_eligible_students(student_list):
    eligible = []

    for student in student_list:
        if student["attendance"] >= 75:
            eligible.append(student["name"])

    return eligible


# Refactored using comprehension and lambda

get_eligible_students_refactored = lambda student_list: [
    student["name"]
    for student in student_list
    if student["attendance"] >= 75
]


# Calculate total fee using comprehension

def get_total_fees(student_list):
    total = 0

    for student in student_list:
        if student["attendance"] >= 75:
            total += student["fee"]

    return total


get_total_fees_refactored = lambda student_list: sum(
    student["fee"]
    for student in student_list
    if student["attendance"] >= 75
)


# Task 4: Bound methods and constructor references

class Student:

    def __init__(self, name, fee):
        self.name = name
        self.fee = fee

    def get_fee(self):
        return self.fee

    def get_details(self):
        return f"{self.name} - Rs.{self.fee}"


# Constructor reference
student_data = [
    ("Arun", 50000),
    ("Bala", 45000),
    ("Charan", 60000),
    ("Divya", 40000)
]

student_objects = list(
    map(lambda data: Student(*data), student_data)
)


# Bound method used with sorted()

class FeeSorter:

    def get_fee(self, student):
        return student.get_fee()


sorter = FeeSorter()

sorted_students = sorted(
    student_objects,
    key=sorter.get_fee
)


# Bound method used with map()

def get_student_details(student):
    return student.get_details()


student_details = list(
    map(get_student_details, sorted_students)
)


# Dictionary dispatch table

class FeeOperations:

    def calculate_fee(self, amount):
        return amount

    def add_fee(self, amount):
        return amount + 1000

    def reduce_fee(self, amount):
        return amount - 1000


fee_operations = FeeOperations()

dispatch = {
    "calculate": fee_operations.calculate_fee,
    "add": fee_operations.add_fee,
    "reduce": fee_operations.reduce_fee
}


def execute_operation(operation, amount):
    if operation not in dispatch:
        raise ValueError("Invalid fee operation")

    return dispatch[operation](amount)


# Task 5: Closure late-binding problem

# Incorrect implementation

def create_lambdas_wrong():
    functions = []

    for i in range(3):
        functions.append(lambda: i)

    return functions


# Correct implementation using default arguments

def create_lambdas_correct():
    functions = []

    for i in range(3):
        functions.append(lambda i=i: i)

    return functions
