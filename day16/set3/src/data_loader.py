
import csv
from datetime import datetime

from src.exceptions import DataQualityError


def load_sales(filename):

    records = []
    errors = []

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                try:
                    if not row["price"]:
                        raise ValueError("Price is missing")

                    price = float(row["price"])

                    if price < 0:
                        raise ValueError("Price cannot be negative")

                except (ValueError, KeyError) as e:
                    raise DataQualityError(
                        f"Invalid price in order {row.get('order_id', 'Unknown')}"
                    ) from e

                record = {
                    "order_id": int(row["order_id"]),
                    "customer_id": row["customer_id"],
                    "category": row["category"],
                    "region": row["region"],
                    "city": row["city"],
                    "order_date": datetime.strptime(
                        row["order_date"], "%Y-%m-%d"
                    ),
                    "price": price
                }

                records.append(record)

            except DataQualityError as e:
                errors.append(str(e))
                print("Data quality error:", e)

    return records, errors
