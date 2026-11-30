
from abc import ABC, abstractmethod
from enum import Enum


# 1. Enum
class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


# 2. Abstract Vehicle Class
class Vehicle(ABC):

    def __init__(self, registration_number, mileage, vehicle_type):
        self.registration_number = registration_number
        self.mileage = mileage
        self.vehicle_type = vehicle_type

    # Encapsulation: Registration Number
    @property
    def registration_number(self):
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value):
        if not value or not value.strip():
            raise ValueError("Invalid registration number")
        self.__registration_number = value

    # Encapsulation: Mileage
    @property
    def mileage(self):
        return self.__mileage

    @mileage.setter
    def mileage(self, value):
        if value < 0:
            raise ValueError("Mileage cannot be negative")
        self.__mileage = value

    @abstractmethod
    def daily_rate(self):
        pass

    @abstractmethod
    def late_fee(self, days):
        pass


# 3. Car Class
class Car(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.CAR)

    def daily_rate(self):
        return 2000

    def late_fee(self, days):
        return days * 500


# 4. Bike Class
class Bike(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.BIKE)

    def daily_rate(self):
        return 500

    def late_fee(self, days):
        return days * 100


# 5. Van Class
class Van(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.VAN)

    def daily_rate(self):
        return 3000

    def late_fee(self, days):
        return days * 700


# 6. Customer Class
class Customer:

    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


# 7. Rental Class (Composition)
class Rental:

    def __init__(self, rental_id, vehicle, customer, days, late_days=0):
        self.rental_id = rental_id
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days

    def calculate_amount(self):
        rental_cost = self.vehicle.daily_rate() * self.days
        late_charge = self.vehicle.late_fee(self.late_days)
        return rental_cost + late_charge

    def display(self):
        print(
            f"{self.rental_id:<10}"
            f"{self.customer.name:<15}"
            f"{self.vehicle.vehicle_type.value:<10}"
            f"{self.days:<10}"
            f"Rs.{self.calculate_amount():.2f}"
        )


# 8. Create Customers
c1 = Customer(101, "Arun")
c2 = Customer(102, "Priya")
c3 = Customer(103, "Kumar")
c4 = Customer(104, "Divya")


# 9. Create Vehicles
car1 = Car("TN01AB1234", 15000)
bike1 = Bike("TN02CD5678", 8000)
van1 = Van("TN03EF9012", 25000)
car2 = Car("TN04GH3456", 12000)


# 10. Create Rentals
rentals = [
    Rental(1, car1, c1, 3, 1),
    Rental(2, bike1, c2, 2, 0),
    Rental(3, van1, c3, 4, 2),
    Rental(4, car2, c4, 5, 1)
]


# 11. Display Rental Details
print("\n========== VEHICLE RENTAL REPORT ==========")
print(
    f"{'Rental ID':<10}"
    f"{'Customer':<15}"
    f"{'Vehicle':<10}"
    f"{'Days':<10}"
    f"Amount"
)
print("-" * 60)

total_revenue = 0

# Single polymorphic loop
for rental in rentals:
    rental.display()
    total_revenue += rental.calculate_amount()

print("-" * 60)
print(f"Total Revenue: Rs.{total_revenue:.2f}")


# 12. Display Vehicle Information
print("\n========== VEHICLE INFORMATION ==========")

vehicles = [car1, bike1, van1, car2]

for vehicle in vehicles:
    print(
        f"{vehicle.registration_number} | "
        f"{vehicle.vehicle_type.value} | "
        f"Mileage: {vehicle.mileage} km | "
        f"Daily Rate: Rs.{vehicle.daily_rate()}"
    )


# 13. Refactoring the God Class

# Instead of one God class, responsibilities
# are divided into separate classes.

class Billing:

    def generate_bill(self, rental):
        return rental.calculate_amount()


class RentalReport:

    def print_report(self, rentals):
        print("\n========== RENTAL SUMMARY ==========")

        for rental in rentals:
            print(
                rental.customer.name,
                "-",
                rental.vehicle.vehicle_type.value,
                "- Rs.",
                Billing().generate_bill(rental)
            )


# Generate report
report = RentalReport()
report.print_report(rentals)
