
from itertools import groupby, chain, islice
from collections import defaultdict
from functools import reduce


def get_error_counts_by_hour(errors):

    sorted_errors = sorted(
        errors,
        key=lambda x: x["timestamp"].hour
    )

    counts = {}

    for hour, records in groupby(
        sorted_errors,
        key=lambda x: x["timestamp"].hour
    ):
        counts[hour] = sum(1 for _ in records)

    return counts


def get_first_ten_errors(errors):

    return list(islice(errors, 10))


def group_errors_by_service(errors):

    service_errors = defaultdict(list)

    for error in errors:
        service_errors[error["service"]].append(error)

    return service_errors


def average_response_time(records):

    service_times = defaultdict(list)

    for record in records:
        service_times[record["service"]].append(
            record["response_time"]
        )

    averages = {
        service: sum(times) / len(times)
        for service, times in service_times.items()
    }

    return averages


def maximum_response_time(records):

    times = [record["response_time"] for record in records]

    if not times:
        return 0

    reduce_max = reduce(
        lambda a, b: a if a > b else b,
        times
    )

    builtin_max = max(times)

    return reduce_max, builtin_max


def combine_logs(first, second):

    return list(chain(first, second))
