from decorators import log_action

class BillAnalyzer:
    def __init__(self, bills):
        self.bills = bills

    def is_empty(self):
        return len(self.bills) == 0

    @log_action
    def total_amount(self):
        total = 0

        for bill in self.bills:
            total += bill.amount

        return total

    def average_amount(self):
        return self.total_amount() / len(self.bills)

    def most_expensive_bill(self):
        return max(self.bills, key=lambda bill: bill.amount)

    def cheapest_bill(self):
        return min(self.bills, key=lambda bill: bill.amount)

    def total_by_category(self):
        result = {}

        for bill in self.bills:
            category_name = bill.category.value

            if category_name not in result:
                result[category_name] = 0

            result[category_name] += bill.amount

        return result

    @log_action
    def category_statistics(self):
        stats = {}

        for bill in self.bills:
            category_name = bill.category.value

            if category_name not in stats:
                stats[category_name] = {
                    "count": 0,
                    "total": 0
                }

            stats[category_name]["count"] += 1
            stats[category_name]["total"] += bill.amount

        for category_name in stats:
            count = stats[category_name]["count"]
            total = stats[category_name]["total"]

            stats[category_name]["average"] = total / count

        return stats

    def bills_by_category(self, category):
        return [bill for bill in self.bills if bill.category == category]

    def bills_by_shop(self, shop_name):
        searched_shop = shop_name.strip().lower()

        return [bill for bill in self.bills if bill.shop.strip().lower() == searched_shop]

    def bills_greater_than(self, amount):
        return [bill for bill in self.bills if bill.amount > amount]

    def generate_bills_by_category(self, category):
        for bill in self.bills:
            if bill.category == category:
                yield bill

    def generate_bills_greater_than(self, amount):
        for bill in self.bills:
            if bill.amount > amount:
                yield bill

    @log_action
    def suspicious_bills(self):
        suspicious = []

        if self.is_empty():
            return suspicious

        average = self.average_amount()

        for bill in self.bills:
            reasons = []

            if bill.amount > average * 2:
                reasons.append("Kwota jest ponad 2 razy większa niż średnia.")

            if bill.description.strip() == "":
                reasons.append("Opis rachunku jest pusty.")

            if len(reasons) > 0:
                suspicious.append({
                    "bill": bill,
                    "reasons": reasons
                })

        return suspicious

    def count_by_category(self):
        categories = set()

        for bill in self.bills:
            categories.add(bill.category.value)

        return {
            category: len([bill for bill in self.bills if bill.category.value == category])
            for category in categories
        }