"""Entry point for the Pharmacy Stock and Expiry Tracker."""
from pathlib import Path
from src.pharmacy import PharmacyStockManager

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "medicines.csv"


def print_menu():
    print("\n" + "=" * 48)
    print("       PHARMACY STOCK AND EXPIRY TRACKER")
    print("=" * 48)
    print("1. Add a medicine")
    print("2. List all medicines")
    print("3. Update medicine stock")
    print("4. Delete a medicine")
    print("5. Expiry report")
    print("6. Low stock report")
    print("7. Search medicines")
    print("0. Save and exit")


def show_medicines(medicines):
    if not medicines:
        print("No medicines found.")
        return
    print("-" * 92)
    print(f"{'ID':<5} {'Medicine':<20} {'Active ingredient':<22} {'Qty':>6} {'Expiry':<12} {'Category':<15}")
    print("-" * 92)
    for item in medicines:
        print(
            f"{item['id']:<5} {item['name'][:19]:<20} "
            f"{item['active_ingredient'][:21]:<22} {item['quantity']:>6} "
            f"{item['expiry_date']:<12} {item['category'][:14]:<15}"
        )
    print("-" * 92)


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_non_negative_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a whole number (0 or greater).")


def run():
    manager = PharmacyStockManager(DATA_FILE)
    print(f"Loaded {len(manager.medicines)} synthetic medicine records.")

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = read_non_empty("Medicine name: ")
                ingredient = read_non_empty("Active ingredient: ")
                quantity = read_non_negative_int("Quantity: ")
                expiry = read_non_empty("Expiry date (YYYY-MM-DD): ")
                category = read_non_empty("Category: ")
                item = manager.add_medicine(name, ingredient, quantity, expiry, category)
                print(f"Added {item['name']} with ID {item['id']}.")

            elif choice == "2":
                show_medicines(manager.list_medicines())

            elif choice == "3":
                medicine_id = read_non_empty("Medicine ID: ")
                change = input("Enter stock change (+ to add, - to remove): ").strip()
                try:
                    change = int(change)
                except ValueError:
                    print("Stock change must be a whole number.")
                    continue
                item = manager.update_stock(medicine_id, change)
                print(f"{item['name']} stock is now {item['quantity']}.")

            elif choice == "4":
                medicine_id = read_non_empty("Medicine ID to delete: ")
                deleted = manager.delete_medicine(medicine_id)
                print(f"Deleted {deleted['name']}.")

            elif choice == "5":
                print("\nEXPIRY REPORT")
                for item, status, days in manager.expiry_report():
                    print(f"{item['name']} (ID {item['id']}): {status} — {days} day(s)")

            elif choice == "6":
                print("\nLOW STOCK REPORT")
                low = manager.low_stock_report()
                show_medicines(low)
                if not low:
                    print("There are no medicines below the low-stock threshold.")

            elif choice == "7":
                term = read_non_empty("Search by name or active ingredient: ")
                show_medicines(manager.search_medicines(term))

            elif choice == "0":
                manager.save()
                print("Data saved. Goodbye!")
                break

            else:
                print("Invalid option. Choose a number from 0 to 7.")

        except (ValueError, KeyError, FileNotFoundError) as error:
            print(f"Could not complete the operation: {error}")


if __name__ == "__main__":
    run()
