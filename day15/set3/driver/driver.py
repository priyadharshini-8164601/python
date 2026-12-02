
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from datetime import date, datetime, timezone

from src.app import (
    invoices,
    calculate_due_date,
    calculate_overdue_days,
    convert_timestamp,
    get_timezone_details,
    next_working_day,
    find_invoice,
    get_invoice_details,
    get_overdue_invoices
)


print("=" * 55)
print("       INVOICE DUE-DATE AND TIME-ZONE CALCULATOR")
print("=" * 55)


# Task 1: Due date and overdue days

print("\n1. INVOICE DUE DATES")

today = date(2026, 12, 2)

for invoice in invoices:
    due_date = calculate_due_date(invoice["invoice_date"])

    overdue_days = calculate_overdue_days(due_date, today)

    print(
        f"{invoice['invoice_id']} | "
        f"Due Date: {due_date} | "
        f"Overdue Days: {overdue_days}"
    )


# Task 2: Time-zone conversions

print("\n2. TIME-ZONE CONVERSIONS")

timestamp = datetime(
    2026, 12, 2, 12, 0,
    tzinfo=timezone.utc
)

timezone_details = get_timezone_details(timestamp)

for zone, converted_time in timezone_details.items():
    print(f"{zone}: {converted_time}")


# Naive versus aware datetime

print("\nNaive datetime:", datetime(2026, 12, 2, 12, 0))
print("Aware datetime:", timestamp)


# Task 3: Next working day

print("\n3. NEXT WORKING DAY")

holidays = [
    date(2026, 12, 7)
]

start_dates = [
    date(2026, 12, 4),   # Friday
    date(2026, 12, 5),   # Saturday
    date(2026, 12, 11)   # Friday
]

for start_date in start_dates:
    result = next_working_day(start_date, holidays)

    print(f"From {start_date} -> {result}")


# Task 4: Optional invoice handling

print("\n4. NONE HANDLING")

print("Existing invoice:",
      get_invoice_details(invoices, "INV101"))

print("Missing invoice:",
      get_invoice_details(invoices, "INV999"))

invoice = find_invoice(invoices, "INV103")

if invoice is not None:
    print("Found invoice amount:", invoice["amount"])


# Task 5: Sort overdue invoices

print("\n5. SORTED OVERDUE INVOICES")

overdue_invoices = get_overdue_invoices(invoices, today)

for invoice in overdue_invoices:
    print(
        f"{invoice['invoice_id']} | "
        f"Overdue: {invoice['overdue_days']} days | "
        f"Amount: Rs.{invoice['amount']} | "
        f"Due Date: {invoice['due_date']}"
    )


# Additional boundary and time-zone tests

print("\n6. TIME-ZONE AND BOUNDARY TEST CASES")

# Case 1: UTC to India
case1 = convert_timestamp(
    datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc),
    "Asia/Kolkata"
)
print("Case 1 - India:", case1)

# Case 2: UTC to New York during winter
case2 = convert_timestamp(
    datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc),
    "America/New_York"
)
print("Case 2 - New York winter:", case2)

# Case 3: UTC to New York during summer
case3 = convert_timestamp(
    datetime(2026, 6, 2, 12, 0, tzinfo=timezone.utc),
    "America/New_York"
)
print("Case 3 - New York summer:", case3)

# Case 4: UTC midnight crossing into previous day in New York
case4 = convert_timestamp(
    datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc),
    "America/New_York"
)
print("Case 4 - Previous day:", case4)

# Case 5: Naive datetime rejection
try:
    convert_timestamp(
        datetime(2026, 12, 2, 12, 0),
        "Asia/Kolkata"
    )
except ValueError as error:
    print("Case 5 - Naive datetime:", error)


# Unit test style assertions

print("\n7. TEST CASES")

assert calculate_due_date(date(2026, 11, 1)) == date(2026, 12, 1)

assert calculate_overdue_days(
    date(2026, 12, 1),
    date(2026, 12, 2)
) == 1

# Due today: not overdue
assert calculate_overdue_days(
    date(2026, 12, 2),
    date(2026, 12, 2)
) == 0

# Future due date: not overdue
assert calculate_overdue_days(
    date(2026, 12, 10),
    date(2026, 12, 2)
) == 0

assert case1.hour == 17 and case1.minute == 30
assert case2.hour == 7
assert case3.hour == 8
assert case4.date() == date(2025, 12, 31)

assert next_working_day(
    date(2026, 12, 4),
    holidays
) == date(2026, 12, 8)

assert find_invoice(invoices, "INV999") is None

assert overdue_invoices[0]["invoice_id"] == "INV105"
assert overdue_invoices[0]["overdue_days"] == 33

print("All test cases passed!")

print("\n" + "=" * 55)
print("              PROGRAM COMPLETED")
print("=" * 55)
