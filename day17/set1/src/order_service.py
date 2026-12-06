
from src.db_connection import get_connection


class OrderService:

    # CALL STORED PROCEDURE
    def place_order(self, customer_name, product_id, quantity):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute(
                    "{CALL dbo.usp_PlaceOrder (?, ?, ?)}",
                    (customer_name, product_id, quantity)
                )

                print("Order placed successfully")

            finally:
                cursor.close()

    # SQL INJECTION DEMONSTRATION
    def demonstrate_injection(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                malicious_input = "' OR 1=1 --"

                # Vulnerable query
                unsafe_query = (
                    "SELECT * FROM Orders "
                    "WHERE customer_name = '"
                    + malicious_input + "'"
                )

                print("\nVulnerable Query:")
                print(unsafe_query)

                cursor.execute(unsafe_query)

                unsafe_result = cursor.fetchall()

                print("Unsafe query returned:",
                      len(unsafe_result), "records")

                # Safe parameterised query
                safe_query = """
                    SELECT * FROM Orders
                    WHERE customer_name = ?
                """

                cursor.execute(safe_query, (malicious_input,))

                safe_result = cursor.fetchall()

                print("Safe query returned:",
                      len(safe_result), "records")

            finally:
                cursor.close()

    # READ VIEW USING FETCHONE
    def fetch_one(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute(
                    "SELECT * FROM vw_order_summary"
                )

                record = cursor.fetchone()

                print("\nFETCHONE:")
                print(record)

            finally:
                cursor.close()

    # READ VIEW USING FETCHMANY
    def fetch_many(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute(
                    "SELECT * FROM vw_order_summary"
                )

                records = cursor.fetchmany(3)

                print("\nFETCHMANY:")
                for record in records:
                    print(record)

            finally:
                cursor.close()

    # READ VIEW USING FETCHALL
    def fetch_all(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute(
                    "SELECT * FROM vw_order_summary"
                )

                records = cursor.fetchall()

                print("\nFETCHALL:")
                for record in records:
                    print(record)

            finally:
                cursor.close()
