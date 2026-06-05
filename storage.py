from models import Bill
from validators import BillValidator

class BillStorage:
    def __init__(self):
        self.bills = []

    def add_bill(self, date, shop, nip, category, amount, description):
        BillValidator.validate_bill_data(date, shop, nip, category, amount, description)

        bill = Bill(date, shop, nip, category, amount, description)

        self.bills.append(bill)
        return bill

    def get_all_bills(self):
        return self.bills

    def remove_bill_by_index(self, index):
        if index < 0 or index >= len(self.bills):
            return False

        self.bills.pop(index)
        return True