
from src.order_dao import OrderDAO
from src.order_service import OrderService
from src.concurrency import place_multiple_orders
from src.db_connection import get_connection


def main():

    dao = OrderDAO()
    service = OrderService()

    # TASK 1: CRUD OPERATIONS

    print("\n========== ORDER CRUD ==========")

    order_id = dao.create("Priya", 101, 1)

    print("\nCreated Order ID:", order_id)

    print("\nGetting Order:")
    print(dao.get_by_id(order_id))

    print("\nUpdating Order Status:")
    result = dao.update_status(order_id, "SHIPPED")
    print("Updated:", result)

    print("\nListing Orders:")
    for order in dao.list():
        print(order)

    # TASK 2: STORED PROCEDURE

    print("\n========== STORED PROCEDURE ==========")

    service.place_order("Arun", 102, 2)

    # Demonstrate insufficient stock rollback

    print("\n========== ROLLBACK DEMO ==========")

    with get_connection() as conn:

        cursor = conn.cursor()
        cursor.execute(
            "SELECT stock FROM Inventory WHERE product_id = ?",
            (102,)
        )
        before_stock = cursor.fetchone()[0]
        cursor.close()

    print("Stock before:", before_stock)

    try:
        service.place_order("Kumar", 102, 1000)

    except Exception as e:
        print("Order failed:", e)

    with get_connection() as conn:

        cursor = conn.cursor()
        cursor.execute(
            "SELECT stock FROM Inventory WHERE product_id = ?",
            (102,)
        )
        after_stock = cursor.fetchone()[0]
        cursor.close()

    print("Stock after:", after_stock)

    if before_stock == after_stock:
        print("ROLLBACK SUCCESSFUL")

    # TASK 3: SQL INJECTION

    print("\n========== SQL INJECTION ==========")

    service.demonstrate_injection()

    # TASK 4: VIEW AND FETCH METHODS

    print("\n========== FETCH OPERATIONS ==========")

    service.fetch_one()
    service.fetch_many()
    service.fetch_all()

    # TASK 5: CONCURRENT ORDERS

    print("\n========== CONCURRENT ORDERS ==========")

    place_multiple_orders()

    # DELETE

    print("\n========== DELETE ORDER ==========")

    result = dao.delete(order_id)

    print("Deleted:", result)


if __name__ == "__main__":
    main()
