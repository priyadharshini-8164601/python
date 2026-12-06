
from concurrent.futures import ThreadPoolExecutor
from src.order_service import OrderService


def place_single_order(order_number):

    service = OrderService()

    try:
        service.place_order(
            f"Customer{order_number}",
            102,
            1
        )

        return f"Order {order_number}: Success"

    except Exception as e:

        return f"Order {order_number}: Failed - {e}"


def place_multiple_orders():

    print("\nPlacing 20 orders concurrently...\n")

    with ThreadPoolExecutor(max_workers=5) as executor:

        results = executor.map(
            place_single_order,
            range(1, 21)
        )

        for result in results:
            print(result)
