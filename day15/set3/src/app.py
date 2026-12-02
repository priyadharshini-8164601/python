
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo


# Sample invoice data

invoices = [
    {
        "invoice_id": "INV101",
        "invoice_date": date(2026, 11, 1),
        "amount": 12000,
        "timestamp": datetime(2026, 11, 1, 9, 0, tzinfo=timezone.utc)
    },
    {
        "invoice_id": "INV102",
        "invoice_date": date(2026, 11, 10),
        "amount": 8000,
        "timestamp": datetime(2026, 11, 10, 12, 0, tzinfo=timezone.utc)
    },
    {
        "invoice_id": "INV103",
        "invoice_date": date(2026, 10, 15),
        "amount": 25000,
        "timestamp": datetime(2026, 10, 15, 10, 0, tzinfo=timezone.utc)
    },
    {
        "invoice_id": "INV104",
        "invoice_date": date(2026, 11, 2),
        "amount": 5000,
        "timestamp": datetime(2026, 11, 2, 8, 0, tzinfo=timezone.utc)
    },
    {
        "invoice_id": "INV105",
        "invoice_date": date(2026, 9, 30),
        "amount": 18000,
        "timestamp": datetime(2026, 9, 30, 14, 0, tzinfo=timezone.utc)
    }
]


# Task 1: Calculate due date and overdue days

def calculate_due_date(invoice_date):
    return invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, current_date):
    return max(0, (current_date - due_date).days)


# Task 2: Time-zone conversion using zoneinfo

def convert_timestamp(timestamp, target_timezone):
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("Timestamp must be timezone-aware")

    target_zone = ZoneInfo(target_timezone)

    return timestamp.astimezone(target_zone)


def get_timezone_details(timestamp):
    return {
        "UTC": convert_timestamp(timestamp, "UTC"),
        "Asia/Kolkata": convert_timestamp(timestamp, "Asia/Kolkata"),
        "America/New_York": convert_timestamp(
            timestamp, "America/New_York"
        )
    }


# Task 3: Find the next working day

def next_working_day(start_date, holidays):
    next_day = start_date + timedelta(days=1)

    while next_day.weekday() >= 5 or next_day in holidays:
        next_day += timedelta(days=1)

    return next_day


# Task 4: Optional invoice handling

def find_invoice(invoice_list, invoice_id) -> dict | None:
    return next(
        (
            invoice for invoice in invoice_list
            if invoice["invoice_id"] == invoice_id
        ),
        None
    )


def get_invoice_details(invoice_list, invoice_id):
    invoice = find_invoice(invoice_list, invoice_id)

    if invoice is None:
        return "Invoice not found"

    return (
        f"{invoice['invoice_id']} - "
        f"Rs.{invoice['amount']}"
    )


# Task 5: Sort overdue invoices

def get_overdue_invoices(invoice_list, current_date):
    overdue = []

    for invoice in invoice_list:
        due_date = calculate_due_date(invoice["invoice_date"])

        days = calculate_overdue_days(due_date, current_date)

        if days > 0:
            overdue.append({
                "invoice_id": invoice["invoice_id"],
                "amount": invoice["amount"],
                "due_date": due_date,
                "overdue_days": days
            })

    return sorted(
        overdue,
        key=lambda invoice: (
            invoice["overdue_days"],
            invoice["amount"]
        ),
        reverse=True
    )
