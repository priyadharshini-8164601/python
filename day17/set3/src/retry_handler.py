
import time
from pymongo.errors import PyMongoError


def retry_operation(operation, retries=3, delay=2):

    for attempt in range(1, retries + 1):

        try:
            return operation()

        except PyMongoError as e:

            print(
                f"Database operation failed. "
                f"Attempt {attempt}/{retries}"
            )

            if attempt == retries:
                raise RuntimeError(
                    "Database operation failed after retries"
                ) from e

            time.sleep(delay)
