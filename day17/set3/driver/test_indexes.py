
from src.activity_store import ActivityStore


def main():

    store = ActivityStore()

    print("\n========== UNIQUE INDEX ==========")

    store.create_unique_index()

    print("\n========== TTL INDEX ==========")

    store.create_ttl_index()

    print("\n========== INSERT ACTIVITY ==========")

    store.add_activity(
        101,
        "Completed Python assignment"
    )

    store.add_activity(
        102,
        "Completed SQL assessment"
    )


if __name__ == "__main__":
    main()
