
from datetime import datetime, timezone
from src.mongo_connection import get_database


class ActivityStore:

    def __init__(self):

        self.db = get_database()

        self.feedback_collection = self.db["Feedback"]
        self.activity_collection = self.db["ActivityLogs"]

    # CREATE UNIQUE INDEX
    def create_unique_index(self):

        self.feedback_collection.create_index(
            [
                ("learner_id", 1),
                ("course", 1)
            ],
            unique=True
        )

        print("Unique index created successfully")

    # CREATE TTL INDEX
    def create_ttl_index(self):

        self.activity_collection.create_index(
            "created_at",
            expireAfterSeconds=30 * 24 * 60 * 60
        )

        print("TTL index created successfully")

    # INSERT ACTIVITY LOG
    def add_activity(self, learner_id, activity):

        log = {
            "learner_id": learner_id,
            "activity": activity,
            "created_at": datetime.now(timezone.utc)
        }

        self.activity_collection.insert_one(log)

        print("Activity log inserted successfully")
