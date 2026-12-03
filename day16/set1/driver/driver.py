
from src.payment_processor import process_payments


def main():

    input_file = "input/payments.csv"
    audit_file = "output/audit.log"
    summary_file = "output/error_summary.txt"

    process_payments(
        input_file,
        audit_file,
        summary_file
    )


if __name__ == "__main__":
    main()
