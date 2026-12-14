"""Core logic for the Pharmacy Stock and Expiry Tracker.

All records in the included CSV are synthetic examples, not real patient data.
"""
import csv
from datetime import date, datetime, timedelta
from pathlib import Path

FIELDS = ["id", "name", "active_ingredient", "quantity", "expiry_date", "category"]


class PharmacyStockManager:
    def __init__(self, csv_path, low_stock_threshold=10, expiry_warning_days=30):
        self.csv_path = Path(csv_path)
        self.low_stock_threshold = low_stock_threshold
        self.expiry_warning_days = expiry_warning_days
        self.medicines = []
        self.load()

    @staticmethod
    def validate_expiry_date(value):
        try:
            parsed = datetime.strptime(value, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            raise ValueError("Expiry date must use YYYY-MM-DD format.")
        return parsed

    @staticmethod
    def validate_quantity(quantity):
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a whole number greater than or equal to zero.")
        return quantity

    def load(self):
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.csv_path.exists():
            self.medicines = []
            self.save()
            return
        with self.csv_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != FIELDS:
                raise ValueError("CSV file has an unexpected header.")
            loaded = []
            for row in reader:
                row["quantity"] = int(row["quantity"])
                self.validate_quantity(row["quantity"])
                self.validate_expiry_date(row["expiry_date"])
                loaded.append(row)
        self.medicines = loaded

    def save(self):
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        with self.csv_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(self.medicines)

    def _find(self, medicine_id):
        for item in self.medicines:
            if item["id"] == str(medicine_id):
                return item
        raise KeyError(f"No medicine found with ID {medicine_id}.")

    def _next_id(self):
        numbers = [int(item["id"]) for item in self.medicines if item["id"].isdigit()]
        return str(max(numbers, default=0) + 1)

    def add_medicine(self, name, active_ingredient, quantity, expiry_date, category):
        name = str(name).strip()
        active_ingredient = str(active_ingredient).strip()
        category = str(category).strip()
        if not name or not active_ingredient or not category:
            raise ValueError("Name, active ingredient and category cannot be empty.")
        self.validate_quantity(quantity)
        self.validate_expiry_date(expiry_date)
        item = {
            "id": self._next_id(),
            "name": name,
            "active_ingredient": active_ingredient,
            "quantity": quantity,
            "expiry_date": expiry_date,
            "category": category,
        }
        self.medicines.append(item)
        self.save()
        return item.copy()

    def list_medicines(self):
        return [item.copy() for item in sorted(self.medicines, key=lambda x: x["name"].lower())]

    def update_stock(self, medicine_id, change):
        if isinstance(change, bool) or not isinstance(change, int):
            raise ValueError("Stock change must be a whole number.")
        item = self._find(medicine_id)
        new_quantity = item["quantity"] + change
        if new_quantity < 0:
            raise ValueError("Stock cannot become negative.")
        item["quantity"] = new_quantity
        self.save()
        return item.copy()

    def delete_medicine(self, medicine_id):
        item = self._find(medicine_id)
        self.medicines.remove(item)
        self.save()
        return item.copy()

    def expiry_report(self, today=None):
        today = today or date.today()
        results = []
        for item in self.medicines:
            expiry = self.validate_expiry_date(item["expiry_date"])
            days_left = (expiry - today).days
            if days_left < 0:
                status = "EXPIRED"
            elif days_left <= self.expiry_warning_days:
                status = "EXPIRING SOON"
            else:
                status = "OK"
            results.append((item.copy(), status, days_left))
        return sorted(results, key=lambda row: row[2])

    def low_stock_report(self):
        return [
            item.copy() for item in self.medicines
            if item["quantity"] < self.low_stock_threshold
        ]

    def search_medicines(self, term):
        term = str(term).strip().casefold()
        if not term:
            raise ValueError("Search term cannot be empty.")
        return [
            item.copy() for item in self.medicines
            if term in item["name"].casefold()
            or term in item["active_ingredient"].casefold()
        ]
