
from src.log_generator import read_logs

from src.log_utils import (
    get_error_counts_by_hour,
    get_first_ten_errors,
    group_errors_by_service,
    average_response_time,
    maximum_response_time
)


def analyze_logs(input_file, output_file):

    records = list(read_logs(input_file))

    errors = [
        record for record in records
        if record["level"] == "ERROR"
    ]

    hourly_counts = get_error_counts_by_hour(errors)

    first_ten = get_first_ten_errors(errors)

    service_groups = group_errors_by_service(errors)

    averages = average_response_time(records)

    reduce_max, builtin_max = maximum_response_time(records)

    with open(output_file, "w", encoding="utf-8") as file:

        file.write("SERVER LOG ANALYTICS REPORT\n")
        file.write("===========================\n\n")

        file.write("ERROR COUNTS PER HOUR\n")

        for hour, count in hourly_counts.items():
            file.write(f"{hour}:00 - {count} errors\n")

        file.write("\nFIRST 10 ERRORS\n")

        for error in first_ten:
            file.write(
                f"{error['timestamp']} | "
                f"{error['service']} | "
                f"{error['response_time']}\n"
            )

        file.write("\nERRORS GROUPED BY SERVICE\n")

        for service, service_records in service_groups.items():
            file.write(
                f"{service}: {len(service_records)} errors\n"
            )

        file.write("\nAVERAGE RESPONSE TIME\n")

        for service, average in averages.items():
            file.write(f"{service}: {average:.2f} ms\n")

        file.write("\nMAXIMUM RESPONSE TIME\n")
        file.write(f"Using reduce: {reduce_max} ms\n")
        file.write(f"Using max: {builtin_max} ms\n")

    print("Log analysis completed.")
    print("Total records:", len(records))
    print("Total errors:", len(errors))
    print("Report generated:", output_file)
