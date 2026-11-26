
# Utility Billing Calculator

def calculate_energy_charge(units: float) -> float:

    if units < 0:
        raise ValueError("Units cannot be negative")

    energy_charge: float = 0.0

    # Slab 1: 0-100 units
    if units <= 100:
        energy_charge = units * 1.50

    # Slab 2: 101-200 units
    elif units <= 200:
        energy_charge = (100 * 1.50) + ((units - 100) * 2.50)

    # Slab 3: 201-400 units
    elif units <= 400:
        energy_charge = (
            (100 * 1.50)
            + (100 * 2.50)
            + ((units - 200) * 4.00)
        )

    # Slab 4: Above 400 units
    else:
        energy_charge = (
            (100 * 1.50)
            + (100 * 2.50)
            + (200 * 4.00)
            + ((units - 400) * 6.00)
        )

    return energy_charge


# Fixed charge based on consumer category
def get_fixed_charge(category: str) -> float:

    match category.lower():

        case "domestic":
            return 50.0

        case "commercial":
            return 150.0

        case "industrial":
            return 300.0

        case _:
            raise ValueError("Invalid consumer category")


# Calculate complete electricity bill
def calculate_bill(
    units: float,
    category: str,
    is_late: bool,
    is_online: bool
) -> dict:

    energy_charge: float = calculate_energy_charge(units)

    fixed_charge: float = get_fixed_charge(category)

    # Conditional expressions are grouped using parentheses.
    # This makes the surcharge/rebate condition explicit.
    surcharge: float = energy_charge * (0.05 if is_late else 0.0)

    rebate: float = energy_charge * (0.02 if is_online else 0.0)

    # Final bill calculation
    total_bill: float = (
        energy_charge + fixed_charge + surcharge - rebate
    )

    return {
        "units": units,
        "category": category.title(),
        "energy_charge": energy_charge,
        "fixed_charge": fixed_charge,
        "surcharge": surcharge,
        "rebate": rebate,
        "total_bill": total_bill
    }


# Display bill details
def display_bill(bill: dict) -> None:

    print(f"\n{'ELECTRICITY BILL':^45}")
    print(f"{'=' * 45}")

    print(f"{'Units Consumed':<25}: {bill['units']:.2f}")
    print(f"{'Consumer Category':<25}: {bill['category']}")
    print(f"{'Energy Charge':<25}: Rs. {bill['energy_charge']:>10.2f}")
    print(f"{'Fixed Charge':<25}: Rs. {bill['fixed_charge']:>10.2f}")
    print(f"{'Late Surcharge':<25}: Rs. {bill['surcharge']:>10.2f}")
    print(f"{'Online Rebate':<25}: Rs. {bill['rebate']:>10.2f}")

    print(f"{'-' * 45}")

    print(f"{'TOTAL BILL':<25}: Rs. {bill['total_bill']:>10.2f}")

    print(f"{'=' * 45}")
