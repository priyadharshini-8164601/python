
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000,
    connectTimeoutMS=5000,
    socketTimeoutMS=5000
)

database = client["LearnerFeedbackDB"]


def get_database():

    try:
        client.admin.command("ping")
        return database

    except Exception:
        raise RuntimeError(
            "Unable to connect to MongoDB. Check whether the server is running."
        )


def close_connection():
    client.close()
