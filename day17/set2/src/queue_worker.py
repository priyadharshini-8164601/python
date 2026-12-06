
import threading
import queue

from concurrent.futures import ThreadPoolExecutor
from src.transfer_service import TransferService


transfer_queue = queue.Queue()


def producer(request):

    transfer_queue.put(request)

    print("Request added:", request)


def worker():

    service = TransferService()

    while True:

        request = transfer_queue.get()

        try:

            if request is None:
                break

            from_account, to_account, amount = request

            print("\nProcessing:", request)

            try:
                service.transfer(
                    from_account,
                    to_account,
                    amount
                )

            except Exception as e:
                print("Transfer failed:", e)

        finally:

            transfer_queue.task_done()


def start_queue_processing():

    requests = [
        (101, 102, 100),
        (101, 103, 200),
        (102, 104, 150),
        (103, 104, 300),
        (104, 101, 250)
    ]

    worker_thread = threading.Thread(target=worker)

    worker_thread.start()

    # Multiple producer threads
    with ThreadPoolExecutor(max_workers=3) as executor:

        executor.map(producer, requests)

    # Wait until all requests are processed
    transfer_queue.join()

    # Stop worker
    transfer_queue.put(None)

    worker_thread.join()

    print("\nAll transfer requests processed")
