
from abc import ABC, abstractmethod
from enum import Enum


# 1. Enum
class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


# 2. Abstract Base Class
class Visit(ABC):

    def __init__(self, patient_id, patient, doctor, visit_type):
        self.__patient_id = patient_id
        self.patient = patient
        self.doctor = doctor
        self.visit_type = visit_type

    # Read-only property
    @property
    def patient_id(self):
        return self.__patient_id

    @abstractmethod
    def calculate_bill(self):
        pass

    def display_bill(self):
        print(
            f"{self.patient_id:<12}"
            f"{self.patient.name:<15}"
            f"{self.doctor.name:<15}"
            f"{self.visit_type.value:<15}"
            f"Rs.{self.calculate_bill():.2f}"
        )


# 3. Outpatient Visit
class OutPatientVisit(Visit):

    def __init__(self, patient_id, patient, doctor, consultation_fee):
        super().__init__(
            patient_id, patient, doctor, VisitType.OUTPATIENT
        )
        self.consultation_fee = consultation_fee

    def calculate_bill(self):
        return self.consultation_fee


# 4. Inpatient Visit
class InPatientVisit(Visit):

    def __init__(self, patient_id, patient, doctor, days, daily_charge):
        super().__init__(
            patient_id, patient, doctor, VisitType.INPATIENT
        )
        self.days = days
        self.daily_charge = daily_charge

    def calculate_bill(self):
        return self.days * self.daily_charge


# 5. Emergency Visit
class EmergencyVisit(Visit):

    def __init__(self, patient_id, patient, doctor,
                 treatment_fee, surcharge):
        super().__init__(
            patient_id, patient, doctor, VisitType.EMERGENCY
        )
        self.treatment_fee = treatment_fee
        self.surcharge = surcharge

    def calculate_bill(self):
        return self.treatment_fee + self.surcharge


# 6. Patient Class
class Patient:

    def __init__(self, patient_id, name, age):
        self.patient_id = patient_id
        self.name = name
        self.age = age


# 7. Doctor Class
class Doctor:

    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


# 8. Create Patients
p1 = Patient(101, "Arun", 25)
p2 = Patient(102, "Priya", 35)
p3 = Patient(103, "Kumar", 50)
p4 = Patient(104, "Divya", 28)
p5 = Patient(105, "Rahul", 45)


# 9. Create Doctors
d1 = Doctor(201, "Dr. Ravi", "General")
d2 = Doctor(202, "Dr. Meena", "Cardiology")
d3 = Doctor(203, "Dr. Kumar", "Emergency")


# 10. Create Visits
visits = [
    OutPatientVisit(101, p1, d1, 500),
    InPatientVisit(102, p2, d2, 3, 2000),
    EmergencyVisit(103, p3, d3, 3000, 1000),
    OutPatientVisit(104, p4, d1, 700),
    InPatientVisit(105, p5, d2, 5, 2500)
]


# 11. Polymorphic Bill Summary
print("\n========== HOSPITAL BILL SUMMARY ==========")

print(
    f"{'Patient ID':<12}"
    f"{'Patient':<15}"
    f"{'Doctor':<15}"
    f"{'Visit Type':<15}"
    f"Bill Amount"
)

print("-" * 75)

total_bill = 0

for visit in visits:
    visit.display_bill()
    total_bill += visit.calculate_bill()

print("-" * 75)
print(f"Total Hospital Revenue: Rs.{total_bill:.2f}")


# 12. Nested List - Department-wise Monthly Totals
# Rows represent departments
# Columns represent months

monthly_totals = [
    [10000, 12000, 15000],
    [20000, 18000, 22000],
    [8000, 10000, 12000]
]

departments = ["General", "Cardiology", "Emergency"]
months = ["Jan", "Feb", "Mar"]

print("\n========== DEPARTMENT MONTHLY TOTALS ==========")

print(f"{'Department':<15}", end="")

for month in months:
    print(f"{month:<12}", end="")

print("Total")

# Row totals
for i in range(len(monthly_totals)):
    row_total = sum(monthly_totals[i])

    print(f"{departments[i]:<15}", end="")

    for amount in monthly_totals[i]:
        print(f"{amount:<12}", end="")

    print(row_total)

# Column totals
print(f"\n{'Total':<15}", end="")

for j in range(len(months)):
    column_total = sum(
        monthly_totals[i][j]
        for i in range(len(monthly_totals))
    )
    print(f"{column_total:<12}", end="")

print(sum(sum(row) for row in monthly_totals))


# 13. Demonstrate Read-only Property
print("\n========== PATIENT IDENTIFIER ==========")
print("Patient ID:", visits[0].patient_id)

# The following will raise AttributeError:
# visits[0].patient_id = 999


# 14. Wrong Inheritance Example and Composition Alternative

# WRONG DESIGN:
# A Patient is not a Doctor.
# So Patient should not inherit from Doctor.

# class Patient(Doctor):
#     pass

# CORRECT DESIGN:
# Patient and Doctor are separate classes.
# A Visit HAS-A Patient and HAS-A Doctor.
# This is composition.
