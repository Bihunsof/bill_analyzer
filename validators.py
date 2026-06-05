import re
from datetime import datetime

from categories import Category
from exceptions import InvalidBillDataError

class BillValidator:
    DATE_REGEX = r"^\d{4}-\d{2}-\d{2}$"
    NIP_REGEX = r"^\d{10}$"

    @staticmethod
    def validate_date(date):
        if not re.match(BillValidator.DATE_REGEX, date):
            raise InvalidBillDataError("Data musi miec format YYYY-MM-DD.")

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise InvalidBillDataError("Podana data nie istnieje.")


    @staticmethod
    def validate_shop(shop):
        if not shop or shop.strip() == "":
            raise InvalidBillDataError("Nazwa sklepu nie moze byc pusta.")

    @staticmethod
    def validate_nip(nip):
        if not re.match(BillValidator.NIP_REGEX, nip):
            raise InvalidBillDataError("Nip musi skladac sie z 10 cyfr.")

    @staticmethod
    def validate_category(category):
        if not isinstance(category, Category):
            raise InvalidBillDataError("Niepoprawna kategoria rachunku.")

    @staticmethod
    def validate_amount(amount):
        if not isinstance(amount, (int, float)):
            raise InvalidBillDataError("Kwota musi byc liczba.")

        if amount <= 0:
            raise InvalidBillDataError("Kwota musi byc wieksza od 0.")

    @staticmethod
    def validate_description(description):
        if len(description) > 100:
            raise InvalidBillDataError("Opis nie moze byc dluzszy niz 100 znakow.")

    @staticmethod
    def validate_bill_data(date, shop, nip, category, amount, description):
        BillValidator.validate_date(date)
        BillValidator.validate_shop(shop)
        BillValidator.validate_nip(nip)
        BillValidator.validate_category(category)
        BillValidator.validate_amount(amount)
        BillValidator.validate_description(description)