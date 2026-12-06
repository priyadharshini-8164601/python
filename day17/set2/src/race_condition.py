
import threading
import time


balance = 0

lock = threading.Lock()


# WITHOUT LOCK
def unsafe_deposit():

    global balance

    for _ in range(100):

        current = balance

        time.sleep(0.00001)

        balance = current + 1


def demonstrate_race_condition():

    global balance

    balance = 0

    threads = []

    for _ in range(5):

        t = threading.Thread(target=unsafe_deposit)

        threads.append(t)

        t.start()

    for t in threads:
        t.join()

    print("Expected balance:", 500)
    print("Actual balance without lock:", balance)


# WITH LOCK
def safe_deposit():

    global balance

    for _ in range(100):

        with lock:

            balance += 1


def demonstrate_lock():

    global balance

    balance = 0

    threads = []

    for _ in range(5):

        t = threading.Thread(target=safe_deposit)

        threads.append(t)

        t.start()

    for t in threads:
        t.join()

    print("Expected balance:", 500)
    print("Actual balance with lock:", balance)
