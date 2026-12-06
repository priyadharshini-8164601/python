
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

from src.feedback_repository import FeedbackRepository


def load_feedback(learner_id):

    repository = FeedbackRepository()

    return repository.get_feedback(learner_id)


def sequential_loading(learner_ids):

    results = []

    start = perf_counter()

    for learner_id in learner_ids:
        results.append(load_feedback(learner_id))

    end = perf_counter()

    return results, end - start


def concurrent_loading(learner_ids):

    start = perf_counter()

    with ThreadPoolExecutor(max_workers=10) as executor:

        results = list(
            executor.map(load_feedback, learner_ids)
        )

    end = perf_counter()

    return results, end - start


def demonstrate_concurrency():

    learner_ids = list(range(101, 151))

    print("\n========== SEQUENTIAL LOADING ==========")

    sequential_results, sequential_time = sequential_loading(
        learner_ids
    )

    print("Learners processed:", len(sequential_results))
    print("Time taken:", round(sequential_time, 4), "seconds")

    print("\n========== CONCURRENT LOADING ==========")

    concurrent_results, concurrent_time = concurrent_loading(
        learner_ids
    )

    print("Learners processed:", len(concurrent_results))
    print("Time taken:", round(concurrent_time, 4), "seconds")

    print("\n========== PERFORMANCE ==========")

    print(
        "Sequential time:",
        round(sequential_time, 4),
        "seconds"
    )

    print(
        "Concurrent time:",
        round(concurrent_time, 4),
        "seconds"
    )

    if concurrent_time > 0:
        improvement = sequential_time / concurrent_time

        print(
            "Speed improvement:",
            round(improvement, 2),
            "times"
        )
