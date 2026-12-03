
from datetime import datetime


def read_logs(filename):

    with open(filename, "r", encoding="utf-8") as file:

        for line in file:

            try:
                parts = line.strip().split("|")

                if len(parts) != 4:
                    raise ValueError("Invalid log format")

                timestamp = datetime.strptime(
                    parts[0].strip(),
                    "%Y-%m-%d %H:%M:%S"
                )

                record = {
                    "timestamp": timestamp,
                    "service": parts[1].strip(),
                    "level": parts[2].strip(),
                    "response_time": float(parts[3].strip())
                }

                yield record

            except ValueError as e:
                print("Skipping malformed line:", line.strip(), "|", e)
