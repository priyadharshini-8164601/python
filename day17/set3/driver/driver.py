
from src.learner_service import LearnerService


def main():

    service = LearnerService()

    print("\n========== LEARNER DETAILS ==========")

    result = service.get_learner_details(101)

    if result:

        print("\nSQL SERVER DATA:")
        print(result["learner_details"])

        print("\nMONGODB FEEDBACK:")

        for feedback in result["feedback"]:
            print(feedback)


if __name__ == "__main__":
    main()
