
from src.db_connection import get_connection


class OrderDAO:

    # CREATE
    def create(self, customer_name, product_id, quantity):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                query = """
                    INSERT INTO Orders
                    (customer_name, product_id, quantity,
                     total_amount, status)

                    OUTPUT INSERTED.order_id

                    SELECT ?, ?, ?, price * ?, 'PENDING'
                    FROM Inventory
                    WHERE product_id = ?
                """

                cursor.execute(
                    query,
                    (customer_name, product_id, quantity,
                     quantity, product_id)
                )

                record = cursor.fetchone()

                if record is None:
                    raise ValueError("Product not found")

                order_id = record[0]

                print("Order created successfully")

                return int(order_id)

            finally:
                cursor.close()

    # READ
    def get_by_id(self, order_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                query = """
                    SELECT * FROM Orders
                    WHERE order_id = ?
                """

                cursor.execute(query, (order_id,))

                return cursor.fetchone()

            finally:
                cursor.close()

    # UPDATE
    def update_status(self, order_id, status):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                query = """
                    UPDATE Orders
                    SET status = ?
                    WHERE order_id = ?
                """

                cursor.execute(query, (status, order_id))

                return cursor.rowcount > 0

            finally:
                cursor.close()

    # DELETE
    def delete(self, order_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                query = """
                    DELETE FROM Orders
                    WHERE order_id = ?
                """

                cursor.execute(query, (order_id,))

                return cursor.rowcount > 0

            finally:
                cursor.close()

    # LIST
    def list(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute("SELECT * FROM Orders")

                return cursor.fetchall()

            finally:
                cursor.close()
