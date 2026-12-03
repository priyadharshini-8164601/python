
import os

from src.data_loader import load_sales

from src.sales_analytics import (
    revenue_per_category,
    top_n_customers,
    partition_orders,
    month_wise_sales,
    repeat_customers,
    average_basket,
    average_price_per_category,
    region_city_order_count
)


def main():

    input_file = "input/sales.csv"
    output_file = "output/sales_report.txt"

    os.makedirs("output", exist_ok=True)

    records, errors = load_sales(input_file)

    if not records:
        print("No valid sales records found.")
        return

    revenue = revenue_per_category(records)

    top_customers = top_n_customers(records, 5)

    high_orders, low_orders = partition_orders(records)

    monthly_sales = month_wise_sales(records)

    repeat = repeat_customers(records)

    basket = average_basket(records)

    category_average = average_price_per_category(records)

    region_city = region_city_order_count(records)

    with open(output_file, "w", encoding="utf-8") as file:

        file.write("SALES ANALYTICS REPORT\n")
        file.write("======================\n\n")

        file.write(f"Total valid records: {len(records)}\n")
        file.write(f"Invalid records: {len(errors)}\n\n")

        file.write("1. REVENUE PER CATEGORY\n")

        for category, total in revenue.items():
            file.write(f"{category}: {total:.2f}\n")

        file.write("\n2. TOP 5 CUSTOMERS\n")

        for customer, total in top_customers:
            file.write(f"{customer}: {total:.2f}\n")

        file.write("\n3. HIGH VALUE ORDERS\n")
        file.write(f"Count: {len(high_orders)}\n")

        file.write("\nLOW VALUE ORDERS\n")
        file.write(f"Count: {len(low_orders)}\n")

        file.write("\n4. MONTH-WISE SALES\n")

        for month, total in sorted(monthly_sales.items()):
            file.write(f"Month {month}: {total:.2f}\n")

        file.write("\n5. REPEAT CUSTOMERS\n")

        for customer, count in repeat.items():
            file.write(f"{customer}: {count} orders\n")

        file.write("\n6. AVERAGE BASKET VALUE\n")
        file.write(f"{basket:.2f}\n")

        file.write("\nAVERAGE PRICE PER CATEGORY\n")

        for category, avg in category_average.items():
            file.write(f"{category}: {avg:.2f}\n")

        file.write("\nREGION -> CITY -> ORDER COUNT\n")

        for region, cities in region_city.items():
            file.write(f"\n{region}\n")

            for city, count in cities.items():
                file.write(f"  {city}: {count}\n")

        file.write("\nDATA QUALITY ERRORS\n")

        for error in errors:
            file.write(error + "\n")

    print("\nSales analytics completed.")
    print("Valid records:", len(records))
    print("Invalid records:", len(errors))
    print("Report generated:", output_file)


if __name__ == "__main__":
    main()
