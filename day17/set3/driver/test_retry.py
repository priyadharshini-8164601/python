
from src.retry_handler import retry_operation
from src.mongo_connection import get_database


def main():

    print("\n========== RETRY HANDLING ==========")

    try:

        db = get_database()

        def fetch_feedback():
            return list(
                db["Feedback"].find({"learner_id": 101})
            )

        result = retry_operation(fetch_feedback)

        print("Feedback retrieved successfully")
        print("Records:", len(result))

    except Exception as e:

        print("Final error:", e)


if __name__ == "__main__":
    main()
