
from src.db_connection import get_connection, CONNECTION_STRING
import pyodbc


class TransferService:

    # NORMAL TRANSFER USING PYODBC
    def transfer(self, from_account, to_account, amount):

        if amount <= 0 or from_account == to_account:
            raise ValueError("Invalid transfer details")

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                # Debit amount from sender
                cursor.execute(
                    """
                    UPDATE Accounts
                    SET balance = balance - ?
                    WHERE account_id = ?
                    AND balance >= ?
                    """,
                    (amount, from_account, amount)
                )

                if cursor.rowcount == 0:
                    raise ValueError(
                        "Insufficient balance or invalid source account"
                    )

                # Credit amount to receiver
                cursor.execute(
                    """
                    UPDATE Accounts
                    SET balance = balance + ?
                    WHERE account_id = ?
                    """,
                    (amount, to_account)
                )

                if cursor.rowcount == 0:
                    raise ValueError("Receiver account not found")

                # Store transfer history
                cursor.execute(
                    """
                    INSERT INTO TransferHistory
                    (from_account, to_account, amount)
                    VALUES (?, ?, ?)
                    """,
                    (from_account, to_account, amount)
                )

            finally:
                cursor.close()

        print("Transfer successful")

    # STORED PROCEDURE WITH OUTPUT PARAMETERS
    def transfer_using_procedure(
        self, from_account, to_account, amount
    ):

        conn = None
        cursor = None

        try:
            # Stored procedure manages its own transaction
            conn = pyodbc.connect(
                CONNECTION_STRING,
                autocommit=True
            )

            cursor = conn.cursor()

            query = """
                DECLARE @status INT;
                DECLARE @message VARCHAR(200);

                EXEC dbo.usp_TransferFunds
                    ?, ?, ?, @status OUTPUT, @message OUTPUT;

                SELECT @status, @message;
            """

            cursor.execute(
                query,
                (from_account, to_account, amount)
            )

            result = cursor.fetchone()

            if result is None:
                raise RuntimeError("No response received from procedure")

            status = result[0]
            message = result[1]

            if status == 1:
                print("Procedure:", message)
            else:
                print("Procedure failed:", message)

        except Exception as e:
            print("Stored procedure error:", e)

        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()
