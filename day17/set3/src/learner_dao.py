
from src.db_connection import get_connection


class LearnerDAO:

    def get_learner_progress(self, learner_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            try:
                cursor.execute(
                    """
                    SELECT learner_id, learner_name, course, progress
                    FROM vw_learner_progress
                    WHERE learner_id = ?
                    """,
                    (learner_id,)
                )

                record = cursor.fetchone()

                if record is None:
                    return None

                return {
                    "learner_id": record[0],
                    "learner_name": record[1],
                    "course": record[2],
                    "progress": record[3]
                }

            finally:
                cursor.close()
