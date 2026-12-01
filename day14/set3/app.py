
import heapq
from functools import total_ordering
from datetime import datetime, timedelta


# Learner class
@total_ordering
class Learner:

    def __init__(self, learner_id, name, course, senior,
                 registered_at, score, prerequisites):
        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.senior = senior
        self.registered_at = registered_at
        self.score = score
        self.prerequisites = set(prerequisites)

    def sort_key(self):
        return (self.course, -self.score, self.name)

    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.sort_key() == other.sort_key()

    def __lt__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.sort_key() < other.sort_key()

    def __str__(self):
        return f"{self.learner_id} - {self.name} - {self.course} - Score: {self.score}"


# Sample learner data
base_time = datetime(2026, 12, 1, 9, 0)

learners = [
    Learner("L101", "Arun", "Python", True, base_time, 85, ["Programming"]),
    Learner("L102", "Bala", "Python", False, base_time + timedelta(minutes=10), 90, ["Programming"]),
    Learner("L103", "Cathy", "Java", True, base_time + timedelta(minutes=5), 88, ["Programming"]),
    Learner("L104", "David", "Python", True, base_time + timedelta(minutes=15), 95, ["Programming"]),
    Learner("L105", "Eva", "Java", False, base_time + timedelta(minutes=20), 92, ["Programming"]),
    Learner("L106", "Frank", "Python", False, base_time + timedelta(minutes=25), 80, ["Programming"]),
    Learner("L107", "Gita", "Java", True, base_time + timedelta(minutes=30), 89, ["Programming"]),
    Learner("L108", "Hari", "Python", True, base_time + timedelta(minutes=35), 87, ["Programming"]),
    Learner("L109", "Isha", "Java", False, base_time + timedelta(minutes=40), 91, ["Programming"]),
    Learner("L110", "John", "Python", False, base_time + timedelta(minutes=45), 84, ["Programming"]),
    Learner("L102", "Bala", "Python", False, base_time + timedelta(minutes=50), 90, ["Programming"]),
    Learner("L111", "Kavi", "Java", True, base_time + timedelta(minutes=55), 86, ["Programming"])
]


# 1. Waitlist using heapq
waitlist = []

for learner in learners:
    heapq.heappush(
        waitlist,
        (
            -int(learner.senior),
            learner.registered_at,
            learner.learner_id,
            learner
        )
    )

print("1. WAITLIST PRIORITY")


# 2. Remove duplicate registrations
unique_learners = []
seen = set()

while waitlist:
    item = heapq.heappop(waitlist)
    learner = item[3]

    duplicate_key = (learner.learner_id, learner.course)

    if duplicate_key not in seen:
        seen.add(duplicate_key)
        unique_learners.append(learner)

duplicates_removed = len(learners) - len(unique_learners)

print("Original registrations:", len(learners))
print("Unique registrations:", len(unique_learners))
print("Duplicates removed:", duplicates_removed)


# 3. Promote learners based on available seats
seats = {
    "Python": 3,
    "Java": 2
}

promoted = []
remaining_seats = seats.copy()

for learner in unique_learners:
    if remaining_seats.get(learner.course, 0) > 0:
        promoted.append(learner)
        remaining_seats[learner.course] -= 1

print("\n2. PROMOTED LEARNERS")

for learner in promoted:
    print(learner)


# Sort final roster using a key function
print("\n3. FINAL ROSTER")

final_roster = sorted(
    promoted,
    key=lambda learner: (
        learner.course,
        -learner.score,
        learner.name
    )
)

for learner in final_roster:
    print(learner)


# Comparator-style sorting using total_ordering
print("\nCOMPARATOR-STYLE SORTING")

comparator_roster = sorted(promoted)

for learner in comparator_roster:
    print(learner)


# 4. Generator-based iterator
def learner_batches(roster, batch_size):
    for i in range(0, len(roster), batch_size):
        yield roster[i:i + batch_size]


print("\n4. LEARNER BATCHES")

for batch_no, batch in enumerate(
    learner_batches(final_roster, 2), start=1
):
    print("Batch", batch_no)

    for learner in batch:
        print(learner.name)


# 5. Frozenset prerequisites
mandatory_courses = frozenset({
    "Programming",
    "Computer Basics"
})

print("\n5. PREREQUISITE ELIGIBILITY")

completed_courses = {
    "Programming",
    "Computer Basics",
    "Mathematics"
}

if mandatory_courses.issubset(completed_courses):
    print("Learner is eligible")
else:
    print("Learner is not eligible")

print("Missing prerequisites:",
      mandatory_courses - completed_courses)
