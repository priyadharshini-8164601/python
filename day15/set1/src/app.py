
from functools import reduce, partial
from datetime import date


# Sample order data
orders = [
    {
        "order_id": 101,
        "amount": 1500,
        "pincode": "642001",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "UPI",
        "tax_rate": 0.05
    },
    {
        "order_id": 102,
        "amount": 2000,
        "pincode": "641001",
        "stock": True,
        "coupon_expiry": date(2026, 11, 30),
        "payment_mode": "CARD",
        "tax_rate": 0.05
    },
    {
        "order_id": 103,
        "amount": 0,
        "pincode": "642001",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "UPI",
        "tax_rate": 0.05
    },
    {
        "order_id": 104,
        "amount": 3000,
        "pincode": "600001",
        "stock": False,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "CARD",
        "tax_rate": 0.05
    },
    {
        "order_id": 105,
        "amount": 2500,
        "pincode": "642101",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "COD",
        "tax_rate": 0.05
    },
    {
        "order_id": 106,
        "amount": 500,
        "pincode": "641002",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "UPI",
        "tax_rate": 0.05
    },
    {
        "order_id": 107,
        "amount": 4500,
        "pincode": "600002",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "CARD",
        "tax_rate": 0.05
    },
    {
        "order_id": 108,
        "amount": 1800,
        "pincode": "642002",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "UPI",
        "tax_rate": 0.05
    },
    {
        "order_id": 109,
        "amount": 1200,
        "pincode": "12345",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "UPI",
        "tax_rate": 0.05
    },
    {
        "order_id": 110,
        "amount": 3500,
        "pincode": "641003",
        "stock": True,
        "coupon_expiry": date(2026, 12, 31),
        "payment_mode": "CASH",
        "tax_rate": 0.05
    }
]


# Task 1: Five validation rules

today = date(2026, 12, 2)

valid_amount = lambda order: order["amount"] > 0

valid_pincode = lambda order: (
    order["pincode"].isdigit()
    and len(order["pincode"]) == 6
)

stock_available = lambda order: order["stock"]

coupon_not_expired = lambda order: order["coupon_expiry"] >= today

payment_allowed = lambda order: (
    order["payment_mode"] in ["UPI", "CARD", "COD"]
)


# Task 2: Combining validation rules

def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)


def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)


def negate(rule):
    return lambda order: not rule(order)


# Combine all five rules
validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed
)


def get_valid_orders(order_list):
    return list(filter(validate_order, order_list))


# Task 3: map() and reduce()

def calculate_total(order):
    return order["amount"]


def calculate_total_payable(order):
    return order["amount"] * (1 + order["tax_rate"])


def calculate_highest_order(order_list):
    if not order_list:
        raise ValueError("Order list cannot be empty")

    return reduce(
        lambda a, b: a if a["amount"] > b["amount"] else b,
        order_list
    )


# Task 4: functools.partial for state tax calculators

def calculate_tax(amount, tax_rate):
    return amount * tax_rate


tamil_nadu_tax = partial(calculate_tax, tax_rate=0.05)
kerala_tax = partial(calculate_tax, tax_rate=0.08)
karnataka_tax = partial(calculate_tax, tax_rate=0.07)


# Task 5: None handling

def find_order_by_id(order_list, order_id):
    return next(
        (order for order in order_list
         if order["order_id"] == order_id),
        None
    )


def get_order_details(order_list, order_id):
    if (order := find_order_by_id(order_list, order_id)) is None:
        return "Order not found"

    return f"Order {order_id}: Rs.{order['amount']}"


# Before: Silent None return

def old_find_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:
            return order
    return None


# After: Explicit Optional return with guard clause

def new_find_order(order_id):
    order = find_order_by_id(orders, order_id)

    if order is None:
        return "Order not found"

    return order
