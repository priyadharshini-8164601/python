
import sys
from pathlib import Path

# Add project root to Python path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.app import (
    orders,
    get_valid_orders,
    calculate_total_payable,
    calculate_highest_order,
    tamil_nadu_tax,
    kerala_tax,
    karnataka_tax,
    get_order_details,
    old_find_order,
    new_find_order,
    or_,
    negate,
    valid_amount,
    stock_available
)


print("=" * 50)
print("       ORDER VALIDATION SYSTEM")
print("=" * 50)


# Task 1 and 2: Validate orders

valid_orders = get_valid_orders(orders)

print("\n1. VALID ORDERS")

for order in valid_orders:
    print(f"Order ID: {order['order_id']} | "
          f"Amount: Rs.{order['amount']}")


print("\n2. COMBINED VALIDATION")

print("Total orders:", len(orders))
print("Valid orders:", len(valid_orders))
print("Invalid orders:", len(orders) - len(valid_orders))

# Demonstrate OR and NOT helpers
alternative_rule = or_(valid_amount, stock_available)
print("Order 101 passes OR rule:",
      alternative_rule(orders[0]))

print("Order 103 has invalid amount:",
      negate(valid_amount)(orders[2]))


# Task 3: map and reduce

print("\n3. TOTAL PAYABLE AND HIGHEST ORDER")

payable_amounts = list(map(calculate_total_payable, valid_orders))

total_payable = sum(payable_amounts)

highest_order = calculate_highest_order(valid_orders)

print(f"Total payable: Rs.{total_payable:.2f}")
print(f"Highest order: {highest_order['order_id']}")
print(f"Highest order value: Rs.{highest_order['amount']}")


# Task 4: Partial functions

print("\n4. STATE TAX CALCULATORS")

amount = 10000

print(f"Tamil Nadu tax: Rs.{tamil_nadu_tax(amount):.2f}")
print(f"Kerala tax: Rs.{kerala_tax(amount):.2f}")
print(f"Karnataka tax: Rs.{karnataka_tax(amount):.2f}")


# Task 5: None handling

print("\n5. NONE HANDLING")

print("Before:", old_find_order(999))
print("After:", new_find_order(999))

print("Existing order:",
      get_order_details(orders, 101))

print("Missing order:",
      get_order_details(orders, 999))


# Additional test cases

print("\n6. TEST CASES")

assert len(valid_orders) == 5
assert calculate_highest_order(valid_orders)["order_id"] == 107
assert old_find_order(999) is None
assert new_find_order(999) == "Order not found"
assert tamil_nadu_tax(10000) == 500
assert kerala_tax(10000) == 800
assert round(karnataka_tax(10000), 2) == 700.00

print("All test cases passed!")

print("\n" + "=" * 50)
print("       PROGRAM COMPLETED")
print("=" * 50)
