
from src.mongo_connection import get_database


class FeedbackRepository:

    def __init__(self):
        self.db = get_database()
        self.collection = self.db["Feedback"]

    # INSERT FEEDBACK
    def add_feedback(self, learner_id, course, rating, comments):

        feedback = {
            "learner_id": learner_id,
            "course": course,
            "rating": rating,
            "comments": comments
        }

        result = self.collection.insert_one(feedback)

        print("Feedback inserted successfully")
        return result.inserted_id

    # FIND FEEDBACK
    def get_feedback(self, learner_id):

        records = self.collection.find(
            {"learner_id": learner_id}
        )

        return list(records)

    # FIND WITH PROJECTION
    def get_feedback_summary(self, learner_id):

        records = self.collection.find(
            {"learner_id": learner_id},
            {
                "_id": 0,
                "course": 1,
                "rating": 1
            }
        )

        return list(records)

    # UPDATE FEEDBACK
    def update_feedback(self, learner_id, rating, comments):

        result = self.collection.update_one(
            {"learner_id": learner_id},
            {
                "$set": {
                    "rating": rating,
                    "comments": comments
                }
            }
        )

        print("Modified records:", result.modified_count)

    # DELETE FEEDBACK
    def delete_feedback(self, learner_id):

        result = self.collection.delete_one(
            {"learner_id": learner_id}
        )

        print("Deleted records:", result.deleted_count)
