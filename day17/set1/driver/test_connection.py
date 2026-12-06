from src.db_connection import get_connection

try:
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT @@SERVERNAME, DB_NAME()")

        print("Database connected successfully!")
        print(cursor.fetchone())

        cursor.close()

except Exception as e:
    print("Connection failed:", e)