
from src.learner_dao import LearnerDAO
from src.feedback_repository import FeedbackRepository


class LearnerService:

    def __init__(self):
        self.learner_dao = LearnerDAO()
        self.feedback_repository = FeedbackRepository()

    def get_learner_details(self, learner_id):

        # Retrieve learner progress from SQL Server
        learner = self.learner_dao.get_learner_progress(
            learner_id
        )

        if learner is None:
            print("Learner not found")
            return None

        # Retrieve feedback from MongoDB
        feedback = self.feedback_repository.get_feedback(
            learner_id
        )

        # Combine both results
        result = {
            "learner_details": learner,
            "feedback": feedback
        }

        return result
