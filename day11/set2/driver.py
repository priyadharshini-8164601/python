
from main import calculate_bill, display_bill


# 12-month consumption data
months: list[str] = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

consumption: list[float] = [
    80, 120, 150, 180, 220, 250,
    300, 350, 400, 420, 450, 500
]

category: str = "domestic"

print(f"\n{'12 MONTH CONSUMPTION STATEMENT':^65}")
print(f"{'=' * 65}")

print(
    f"{'MONTH':<15}"
    f"{'UNITS':>10}"
    f"{'ENERGY CHARGE':>20}"
    f"{'TOTAL BILL':>20}"
)

print(f"{'-' * 65}")

# For loop to process 12 months
for i in range(12):

    bill: dict = calculate_bill(
        consumption[i],
        category,
        False,
        False
    )

    print(
        f"{months[i]:<15}"
        f"{consumption[i]:>10.2f}"
        f"{bill['energy_charge']:>20.2f}"
        f"{bill['total_bill']:>20.2f}"
    )

print(f"{'=' * 65}")


# While loop to accept readings until q
print(f"\n{'CUSTOMER BILLING PORTAL':^45}")
print(f"{'=' * 45}")

while True:

    reading: str = input(
        "\nEnter electricity units (or q to quit): "
    )

    # Exit condition
    if reading.lower() == "q":
        print(f"Exiting billing portal. Thank you!")
        break

    try:
        units: float = float(reading)

        if units < 0:
            print(f"Invalid reading: Units cannot be negative.")
            continue

        consumer_category: str = input(
            "Enter category (domestic/commercial/industrial): "
        )

        late_input: str = input(
            "Is payment late? (yes/no): "
        ).lower()

        online_input: str = input(
            "Is payment online? (yes/no): "
        ).lower()

        if late_input not in ("yes", "no"):
            print(f"Invalid late-payment option.")
            continue

        if online_input not in ("yes", "no"):
            print(f"Invalid online-payment option.")
            continue

        is_late: bool = late_input == "yes"
        is_online: bool = online_input == "yes"

        bill: dict = calculate_bill(
            units,
            consumer_category,
            is_late,
            is_online
        )

        display_bill(bill)

    except ValueError as error:
        print(f"Invalid input: {error}")

print(f"\nBilling session completed.")
