
import csv
from pathlib import Path


def main():
    # Find the CSV file beside this Python script.
    csv_path = Path(__file__).with_name("inventory_data.csv")

    print("Products Requiring Reordering")
    print("--------------------------------")
    reorder_count = 0

    try:
        with csv_path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "product_id", "category", "stock_level", "reorder_threshold"
            }
            if not required_columns.issubset(reader.fieldnames or []):
                raise ValueError("The CSV file is missing one or more required columns.")

            for row in reader:
                product_id = (row.get("product_id") or "").strip()
                category = (row.get("category") or "").strip()
                stock_text = (row.get("stock_level") or "").strip()
                threshold_text = (row.get("reorder_threshold") or "").strip()

                try:
                    # Treat 'Out of Stock' as a stock level of zero.
                    if stock_text.lower() == "out of stock":
                        stock_level = 0.0
                    else:
                        stock_level = float(stock_text)

                    reorder_threshold = float(threshold_text)

                except ValueError:
                    print(
                        f"Skipping {product_id or 'unknown product'}: "
                        "invalid or missing stock/threshold value."
                    )
                    continue

                if stock_level < reorder_threshold:
                    print(f"Product ID: {product_id} | Category: {category}")
                    reorder_count += 1

            print("--------------------------------")
            print(f"Total products requiring reordering: {reorder_count}")

    except FileNotFoundError:
        print(f"Error: Could not find {csv_path.name}.")
    except (OSError, csv.Error, ValueError) as error:
        print(f"Error reading inventory data: {error}")


if __name__ == "__main__":
    main()