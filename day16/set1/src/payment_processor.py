
import csv
from collections import Counter, defaultdict

from src.exceptions import (
    PaymentError,
    ValidationError,
    ReconciliationError,
    InvalidAmountError
)

from src.file_manager import AuditLogger


def process_payments(input_file, audit_file, summary_file):

    failures = []
    mode_totals = defaultdict(float)
    successful_payments = []

    with AuditLogger(audit_file) as audit:

        try:
            with open(input_file, "r", newline="", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    try:
                        payment_id = row["payment_id"]
                        amount_text = row["amount"]
                        payment_mode = row["payment_mode"]

                        if not payment_id or not payment_mode:
                            raise ValidationError("Missing payment details")

                        try:
                            amount = float(amount_text)
                        except ValueError as e:
                            raise InvalidAmountError(
                                f"Invalid amount: {amount_text}"
                            ) from e

                        if amount <= 0:
                            raise InvalidAmountError(
                                f"Amount must be positive: {amount}"
                            )

                        mode_totals[payment_mode] += amount
                        successful_payments.append(payment_id)

                        audit.log(
                            f"SUCCESS | {payment_id} | {amount} | {payment_mode}"
                        )

                    except InvalidAmountError as e:
                        failures.append(("InvalidAmountError", row))
                        audit.log(f"FAILURE | {e}")

                    except KeyError as e:
                        failures.append(("KeyError", row))
                        audit.log(f"FAILURE | Missing column: {e}")

                    except ValidationError as e:
                        failures.append(("ValidationError", row))
                        audit.log(f"FAILURE | {e}")

                    except ReconciliationError as e:
                        failures.append(("ReconciliationError", row))
                        audit.log(f"FAILURE | {e}")

                    except PaymentError as e:
                        failures.append(("PaymentError", row))
                        audit.log(f"FAILURE | {e}")

                    except Exception as e:
                        failures.append(("UnexpectedError", row))
                        audit.log(f"UNEXPECTED ERROR | {e}")

        except FileNotFoundError as e:
            print("Input file not found:", e)
            return

    error_counts = Counter(error_type for error_type, row in failures)

    with open(summary_file, "w", encoding="utf-8") as file:

        file.write("PAYMENT ERROR SUMMARY\n")
        file.write("=====================\n\n")

        file.write("Failure counts:\n")

        for error_type, count in error_counts.items():
            file.write(f"{error_type}: {count}\n")

        file.write("\nPayment mode totals:\n")

        for mode, total in mode_totals.items():
            file.write(f"{mode}: {total:.2f}\n")

        file.write(f"\nSuccessful payments: {len(successful_payments)}\n")
        file.write(f"Failed payments: {len(failures)}\n")

    print("Payment processing completed.")
    print("Successful payments:", len(successful_payments))
    print("Failed payments:", len(failures))
    print("Error summary generated.")
