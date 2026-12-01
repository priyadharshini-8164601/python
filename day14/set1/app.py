
from collections import Counter, defaultdict
from operator import attrgetter
from dataclasses import dataclass
from datetime import datetime, timedelta
import heapq


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


# 30 sample tickets
tickets = []

data = [
    ("Arun", "Login issue", 3, "Technical", False),
    ("Bala", "Payment failed", 5, "Payment", False),
    ("Cathy", "Password reset", 2, "Account", True),
    ("Arun", "Login issue", 4, "Technical", False),
    ("David", "Network error", 4, "Technical", False),
    ("Eva", "Refund request", 5, "Payment", False),
    ("Frank", "App crash", 3, "Technical", True),
    ("Gita", "Profile update", 1, "Account", False),
    ("Hari", "Payment failed", 5, "Payment", False),
    ("Isha", "Login issue", 2, "Technical", False),
    ("John", "Slow application", 3, "Technical", True),
    ("Kavi", "Refund request", 4, "Payment", False),
    ("Latha", "Password reset", 2, "Account", False),
    ("Mano", "Network error", 4, "Technical", False),
    ("Nila", "Account locked", 5, "Account", False),
    ("Arun", "Login issue", 2, "Technical", False),
    ("Bala", "Order issue", 3, "Order", True),
    ("Cathy", "Payment failed", 5, "Payment", False),
    ("David", "App crash", 4, "Technical", False),
    ("Eva", "Profile update", 1, "Account", True),
    ("Frank", "Refund request", 3, "Payment", False),
    ("Gita", "Network error", 4, "Technical", False),
    ("Hari", "Password reset", 2, "Account", True),
    ("Isha", "Order issue", 5, "Order", False),
    ("John", "Login issue", 3, "Technical", False),
    ("Kavi", "App crash", 4, "Technical", False),
    ("Latha", "Refund request", 5, "Payment", False),
    ("Mano", "Account locked", 3, "Account", True),
    ("Nila", "Order issue", 4, "Order", False),
    ("Arun", "Network error", 2, "Technical", True)
]

base_time = datetime(2026, 12, 1, 9, 0)

for i, item in enumerate(data, start=1):
    user, summary, priority, category, resolved = item

    tickets.append(
        Ticket(
            i, user, summary, priority,
            base_time + timedelta(minutes=i * 5),
            category, resolved
        )
    )


# 1. Remove duplicate tickets and keep earliest ticket
unique_tickets = []
seen = set()

for ticket in sorted(tickets, key=attrgetter("created_at")):
    duplicate_key = (ticket.user, ticket.summary)

    if duplicate_key not in seen:
        seen.add(duplicate_key)
        unique_tickets.append(ticket)

print("1. DUPLICATE REMOVAL")
print("Original tickets:", len(tickets))
print("Unique tickets:", len(unique_tickets))
print("Duplicates removed:", len(tickets) - len(unique_tickets))


# 2. Sort by priority descending, creation time and ticket number
sorted_tickets = sorted(
    unique_tickets,
    key=lambda t: (
        -t.priority,
        attrgetter("created_at", "ticket_no")(t)
    )
)

print("\n2. SORTED TICKETS")

for ticket in sorted_tickets[:5]:
    print(
        ticket.ticket_no,
        ticket.user,
        ticket.priority,
        ticket.created_at.strftime("%H:%M")
    )


# 3. Priority queue using heapq
ticket_queue = []

for ticket in unique_tickets:
    heapq.heappush(
        ticket_queue,
        (
            -ticket.priority,
            ticket.created_at,
            ticket.ticket_no,
            ticket
        )
    )

print("\n3. PRIORITY QUEUE")

for _ in range(5):
    item = heapq.heappop(ticket_queue)
    ticket = item[3]

    print(
        ticket.ticket_no,
        ticket.user,
        "Priority:", ticket.priority
    )


# 4. Counter and defaultdict
category_count = Counter(
    ticket.category for ticket in unique_tickets
)

user_tickets = defaultdict(int)

for ticket in unique_tickets:
    user_tickets[ticket.user] += 1

print("\n4. TICKET REPORT")

print("Tickets per category:", dict(category_count))
print("Tickets per user:", dict(user_tickets))


# 5. Custom iterator for unresolved tickets
class UnresolvedTicketIterator:

    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.tickets):
            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


print("\n5. UNRESOLVED TICKETS")

for ticket in UnresolvedTicketIterator(unique_tickets):
    print(ticket.ticket_no, ticket.user, ticket.summary)
