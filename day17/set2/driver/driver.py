
from src.race_condition import (
    demonstrate_race_condition,
    demonstrate_lock
)

from src.timing import (
    demonstrate_io_threads,
    demonstrate_cpu_execution
)

from src.transfer_service import TransferService
from src.db_connection import get_connection
from src.queue_worker import start_queue_processing


def get_balance(account_id):

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute(
            "SELECT balance FROM Accounts WHERE account_id = ?",
            (account_id,)
        )

        result = cursor.fetchone()

        cursor.close()

        return result[0] if result else None


def main():

    service = TransferService()

    # TASK 1: RACE CONDITION

    print("\n========== RACE CONDITION ==========")

    demonstrate_race_condition()

    print("\n========== THREADING LOCK ==========")

    demonstrate_lock()

    # TASK 2: GIL AND EXECUTORS

    print("\n========== I/O BOUND EXPERIMENT ==========")

    demonstrate_io_threads()

    print("\n========== CPU BOUND EXPERIMENT ==========")

    demonstrate_cpu_execution()

    # TASK 3: NORMAL DATABASE TRANSFER

    print("\n========== DATABASE TRANSFER ==========")

    print("Before transfer:")

    print("Priya:", get_balance(101))
    print("Arun:", get_balance(102))

    service.transfer(101, 102, 500)

    print("\nAfter transfer:")

    print("Priya:", get_balance(101))
    print("Arun:", get_balance(102))

    # ROLLBACK DEMONSTRATION

    print("\n========== ROLLBACK DEMO ==========")

    before = get_balance(101)

    print("Balance before:", before)

    try:

        service.transfer(101, 102, 999999)

    except Exception as e:

        print("Transfer error:", e)

    after = get_balance(101)

    print("Balance after:", after)

    if before == after:
        print("ROLLBACK VERIFIED")

    # TASK 4: STORED PROCEDURE

    print("\n========== STORED PROCEDURE ==========")

    service.transfer_using_procedure(
        103, 104, 250
    )

    print("\nTesting stored procedure failure:")

    service.transfer_using_procedure(
        101, 102, 999999
    )

    # TASK 5: QUEUE

    print("\n========== QUEUE PROCESSING ==========")

    start_queue_processing()

    print("\n========== FINAL ACCOUNT BALANCES ==========")

    for account_id in [101, 102, 103, 104]:

        print(
            account_id,
            ":", get_balance(account_id)
        )


if __name__ == "__main__":
    main()
