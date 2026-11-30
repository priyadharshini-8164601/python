
from abc import ABC, abstractmethod
from enum import Enum


# 1. Enum
class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


# 2. Abstract Base Class
class Policy(ABC):

    def __init__(self, policy_number, holder_name, status):
        self.policy_number = policy_number
        self.holder_name = holder_name
        self.status = status

    # Encapsulation using property
    @property
    def policy_number(self):
        return self.__policy_number

    @policy_number.setter
    def policy_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid policy number")
        self.__policy_number = value

    @abstractmethod
    def calculate_premium(self):
        pass

    def display(self):
        print(
            f"{self.policy_number:<12} "
            f"{self.holder_name:<15} "
            f"{self.status.value:<12} "
            f"Rs.{self.calculate_premium():.2f}"
        )


# 3. Motor Policy
class MotorPolicy(Policy):

    def __init__(self, policy_number, holder_name, vehicle_value, status):
        super().__init__(policy_number, holder_name, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self):
        return self.vehicle_value * 0.05


# 4. Health Policy
class HealthPolicy(Policy):

    def __init__(self, policy_number, holder_name, age, status):
        super().__init__(policy_number, holder_name, status)
        self.age = age

    def calculate_premium(self):
        base = 5000
        if self.age > 50:
            return base * 1.5
        return base


# 5. Travel Policy
class TravelPolicy(Policy):

    def __init__(self, policy_number, holder_name, days, status):
        super().__init__(policy_number, holder_name, status)
        self.days = days

    def calculate_premium(self):
        return self.days * 200


# 6. Create 8 policies in a list
policies = [
    MotorPolicy("M101", "Arun", 500000, PolicyStatus.ACTIVE),
    HealthPolicy("H101", "Bala", 45, PolicyStatus.ACTIVE),
    TravelPolicy("T101", "Charan", 10, PolicyStatus.ACTIVE),
    MotorPolicy("M102", "Divya", 800000, PolicyStatus.DRAFT),
    HealthPolicy("H102", "Ezhil", 60, PolicyStatus.ACTIVE),
    TravelPolicy("T102", "Farah", 15, PolicyStatus.LAPSED),
    MotorPolicy("M103", "Gokul", 300000, PolicyStatus.ACTIVE),
    HealthPolicy("H103", "Hari", 35, PolicyStatus.CANCELLED)
]


# Single polymorphic report loop
print("\n========== INSURANCE POLICY REPORT ==========")
print(f"{'Policy No':<12} {'Holder':<15} {'Status':<12} Premium")
print("-" * 60)

for policy in policies:
    policy.display()


# 7. Nested list - Monthly premium collection
# Rows represent regions
# Columns represent months (Jan, Feb, Mar)

collections = [
    [10000, 12000, 15000],
    [8000, 9000, 11000],
    [15000, 14000, 16000]
]

regions = ["North", "South", "East"]
months = ["Jan", "Feb", "Mar"]

print("\n========== MONTHLY COLLECTION ==========")
print(f"{'Region':<12}", end="")

for month in months:
    print(f"{month:<12}", end="")

print("Total")

for i in range(len(collections)):
    row_total = sum(collections[i])

    print(f"{regions[i]:<12}", end="")

    for amount in collections[i]:
        print(f"{amount:<12}", end="")

    print(row_total)


# Column totals
print(f"\n{'Total':<12}", end="")

for j in range(len(months)):
    column_total = sum(collections[i][j] for i in range(len(collections)))
    print(f"{column_total:<12}", end="")

print(sum(sum(row) for row in collections))


# 8. Add Home Policy without modifying existing classes
class HomePolicy(Policy):

    def __init__(self, policy_number, holder_name, property_value, status):
        super().__init__(policy_number, holder_name, status)
        self.property_value = property_value

    def calculate_premium(self):
        return self.property_value * 0.02


home = HomePolicy(
    "HM101",
    "Priya",
    4000000,
    PolicyStatus.ACTIVE
)

policies.append(home)

print("\n========== UPDATED POLICY REPORT ==========")
print(f"{'Policy No':<12} {'Holder':<15} {'Status':<12} Premium")
print("-" * 60)

for policy in policies:
    policy.display()
