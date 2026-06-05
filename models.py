class Bill:
    def __init__(self, date, shop, nip, category, amount, description):
        self.date = date
        self.shop = shop
        self.nip = nip
        self.category = category
        self.amount = amount
        self.description = description

    def to_dict(self):
        return {
            "date": self.date,
            "shop": self.shop,
            "nip": self.nip,
            "category": self.category.value,
            "amount": self.amount,
            "description": self.description
        }

    def __str__(self):
        return (
            f"Bill(date={self.date}, shop={self.shop}, nip={self.nip}, "
            f"category={self.category}, amount={self.amount}, description={self.description})"
        )