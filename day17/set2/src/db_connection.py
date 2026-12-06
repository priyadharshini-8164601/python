
import pyodbc
from contextlib import contextmanager


CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=.\\SQLEXPRESS;"
    "DATABASE=BankTransferDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


@contextmanager
def get_connection():

    conn = None

    try:
        conn = pyodbc.connect(CONNECTION_STRING)

        yield conn

        conn.commit()

    except Exception:

        if conn:
            conn.rollback()

        raise

    finally:

        if conn:
            conn.close()
