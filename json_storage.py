import json
import os

from categories import Category
from models import Bill

class JsonStorage:
    def __init__(self, file_path):
        self.file_path = file_path

    def save_bills(self, bills):
        bills_as_dicts = []

        for bill in bills:
            bills_as_dicts.append(bill.to_dict())

        directory = os.path.dirname(self.file_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(self.file_path, 'w', encoding="utf-8") as file:
            json.dump(bills_as_dicts, file, ensure_ascii=False, indent=4)

    def load_bills(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                bills_as_dicts = json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print("Blad: plik JSON jest uszkodzony.")
            return []

        bills = []

        for bill_data in bills_as_dicts:
            bill = Bill(
                date=bill_data["date"],
                shop=bill_data["shop"],
                nip=bill_data["nip"],
                category=Category(bill_data["category"]),
                amount=bill_data["amount"],
                description=bill_data["description"]
        )
            bills.append(bill)

        return bills