
from collections import Counter
from itertools import groupby
from statistics import mean


# 1. Revenue per category
def revenue_per_category(records):

    categories = {r["category"] for r in records}

    return {
        category: sum(
            r["price"] for r in records
            if r["category"] == category
        )
        for category in categories
    }


# 2. Top N customers
def top_n_customers(records, n=5):

    customer_totals = Counter()

    for record in records:
        customer_totals[record["customer_id"]] += record["price"]

    return customer_totals.most_common(n)


# 3. Partition high and low value orders
def partition_orders(records, threshold=10000):

    high_value = [
        r for r in records if r["price"] >= threshold
    ]

    low_value = [
        r for r in records if r["price"] < threshold
    ]

    return high_value, low_value


# 4. Month-wise sales
def month_wise_sales(records):

    sorted_records = sorted(
        records,
        key=lambda r: r["order_date"].month
    )

    return {
        month: sum(r["price"] for r in group)
        for month, group in groupby(
            sorted_records,
            key=lambda r: r["order_date"].month
        )
    }


# 5. Repeat customers
def repeat_customers(records):

    customer_counts = Counter(
        r["customer_id"] for r in records
    )

    return {
        customer: count
        for customer, count in customer_counts.items()
        if count > 1
    }


# 6. Average basket value
def average_basket(records):

    return mean(
        r["price"] for r in records
    ) if records else 0


# Additional: Average order value using statistics.mean
def average_price_per_category(records):

    categories = {r["category"] for r in records}

    return {
        category: mean(
            r["price"] for r in records
            if r["category"] == category
        )
        for category in categories
    }


# Multi-level grouping: Region -> City -> Order count
def region_city_order_count(records):

    regions = {r["region"] for r in records}

    return {
        region: {
            city: sum(
                1 for r in records
                if r["region"] == region and r["city"] == city
            )
            for city in {
                r["city"] for r in records
                if r["region"] == region
            }
        }
        for region in regions
    }
