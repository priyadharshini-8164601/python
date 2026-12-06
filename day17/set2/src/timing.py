
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


# I/O-BOUND TASK
def io_task(number):

    time.sleep(1)

    return f"I/O Task {number} completed"


# CPU-BOUND TASK
def cpu_task(number):

    total = 0

    for i in range(1000000):

        total += i * i

    return total


def demonstrate_io_threads():

    start = time.perf_counter()

    for i in range(5):
        io_task(i)

    sequential_time = time.perf_counter() - start

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=5) as executor:

        results = list(executor.map(io_task, range(5)))

    thread_time = time.perf_counter() - start

    print("\nI/O-BOUND TIMING")

    print("Sequential:", round(sequential_time, 2), "seconds")

    print("Threads:", round(thread_time, 2), "seconds")


def demonstrate_cpu_execution():

    start = time.perf_counter()

    for i in range(4):
        cpu_task(i)

    sequential_time = time.perf_counter() - start

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        list(executor.map(cpu_task, range(4)))

    thread_time = time.perf_counter() - start

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:

        list(executor.map(cpu_task, range(4)))

    process_time = time.perf_counter() - start

    print("\nCPU-BOUND TIMING")

    print("Sequential:", round(sequential_time, 2), "seconds")

    print("Threads:", round(thread_time, 2), "seconds")

    print("Processes:", round(process_time, 2), "seconds")
