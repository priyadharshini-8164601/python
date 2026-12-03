
import os

from src.log_analyzer import analyze_logs


def main():

    input_file = "input/server.log"
    output_file = "output/error_report.txt"

    os.makedirs("output", exist_ok=True)

    analyze_logs(input_file, output_file)


if __name__ == "__main__":
    main()
