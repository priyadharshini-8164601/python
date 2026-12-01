
from collections import deque
from functools import total_ordering
from typing import TypeVar, Generic


# Product class
@total_ordering
class Product:

    def __init__(self, sku, name, category, stock):
        self.sku = sku
        self.name = name
        self.category = category
        self.stock = stock

    def sort_key(self):
        return (self.category, -self.stock, self.name)

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sort_key() == other.sort_key()

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sort_key() < other.sort_key()

    def __str__(self):
        return f"{self.sku} - {self.name} - {self.category} - Stock: {self.stock}"


# Initial inventory
inventory = {
    "P101": Product("P101", "Laptop", "Electronics", 5),
    "P102": Product("P102", "Mouse", "Electronics", 20),
    "P103": Product("P103", "Keyboard", "Electronics", 8),
    "P104": Product("P104", "Chair", "Furniture", 4),
    "P105": Product("P105", "Table", "Furniture", 12),
    "P106": Product("P106", "Notebook", "Stationery", 30),
    "P107": Product("P107", "Pen", "Stationery", 50)
}


# 1. Add, update, remove and low-stock listing
def add_product(product):
    inventory[product.sku] = product


def update_stock(sku, quantity):
    if sku in inventory:
        inventory[sku].stock = quantity


def remove_product(sku):
    inventory.pop(sku, None)


def low_stock():
    return [
        product for product in inventory.values()
        if product.stock < 10
    ]


print("1. INVENTORY MANAGEMENT")

add_product(Product("P108", "Monitor", "Electronics", 6))
update_stock("P102", 15)
remove_product("P107")

print("Total products:", len(inventory))

print("Low stock products:")
for product in low_stock():
    print(product)


# 2. Sorting using tuple key and total_ordering
print("\n2. SORTED INVENTORY")

sorted_products = sorted(
    inventory.values(),
    key=lambda p: (p.category, -p.stock, p.name)
)

for product in sorted_products:
    print(product)

print("\nTotal ordering comparison:")

p1 = Product("P201", "Laptop", "Electronics", 5)
p2 = Product("P202", "Mouse", "Electronics", 10)

print("p1 < p2:", p1 < p2)
print("p1 > p2:", p1 > p2)


# 3. Recent activity using deque
activity_log = deque(maxlen=10)

movements = [
    "P101: Stock added 5",
    "P102: Stock reduced 3",
    "P103: Stock added 8",
    "P104: Stock reduced 2",
    "P105: Stock added 4",
    "P106: Stock reduced 5",
    "P108: Stock added 6",
    "P101: Stock reduced 1",
    "P102: Stock added 2",
    "P103: Stock reduced 1",
    "P105: Stock reduced 2"
]

for movement in movements:
    activity_log.append(movement)

print("\n3. RECENT ACTIVITY LOG")

for activity in activity_log:
    print(activity)


# 4. Generic Repository
T = TypeVar("T")


class Repository(Generic[T]):

    def __init__(self):
        self.items = {}

    def add(self, key, item: T):
        self.items[key] = item

    def get(self, key):
        return self.items.get(key)

    def remove(self, key):
        self.items.pop(key, None)

    def display(self):
        for item in self.items.values():
            print(item)


class Supplier:

    def __init__(self, supplier_id, name):
        self.supplier_id = supplier_id
        self.name = name

    def __str__(self):
        return f"{self.supplier_id} - {self.name}"


print("\n4. GENERIC REPOSITORY")

product_repo = Repository[Product]()
product_repo.add("P101", inventory["P101"])
product_repo.add("P102", inventory["P102"])

print("Products:")
product_repo.display()

supplier_repo = Repository[Supplier]()
supplier_repo.add("S101", Supplier("S101", "ABC Suppliers"))
supplier_repo.add("S102", Supplier("S102", "XYZ Suppliers"))

print("Suppliers:")
supplier_repo.display()


# 5. Integer caching and is vs ==
print("\n5. INTEGER CACHING AND IDENTITY")

a = int("100")
b = int("100")

print("a == b:", a == b)
print("a is b:", a is b)

x = [10, 20]
y = [10, 20]

print("x == y:", x == y)
print("x is y:", x is y)
