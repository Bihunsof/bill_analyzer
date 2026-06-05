from categories import CATEGORY_MENU
from exceptions import InvalidBillDataError
from validators import BillValidator

class Menu:
    def show_main_menu(self):
        print("\n=== BILL ANALYZER ===")
        print("1. Dodaj rachunek")
        print("2. Pokaz wszystkie rachunki")
        print("3. Pokaz analize")
        print("4. Wyszukaj rachunki po kategorii")
        print("5. Wyszukaj rachunki po sklepie")
        print("6. Pokaz rachunki wieksze niz podana kwota")
        print("7. Pokaz podejrzane rachunki")
        print("8. Eksportuj raport TXT")
        print("9. Usun rachunek")
        print("0. Wyjscie")

    def get_choice(self):
        return input("Wybierz opcje: ").strip()

    def show_categories(self):
        print("\nKategorie:")

        for number, category in CATEGORY_MENU.items():
            print(f"{number}. {category.value}")

    def get_category_choice(self):
        self.show_categories()
        choice = input("Wybierz kategorie: ").strip()

        if choice not in CATEGORY_MENU:
            print("Niepoprawna kategoria. Ustawiono: inne.")
            return CATEGORY_MENU["9"]

        return CATEGORY_MENU[choice]

    def get_bill_data_from_user(self):
        print("\n=== DODAWANIE RACHUNKU ===")

        while True:
            try:
                date = input("Podaj date (YYYY-MM-DD): ").strip()
                BillValidator.validate_date(date)
                break
            except InvalidBillDataError as error:
                print(f"Blad danych: {error}")

        while True:
            try:
                shop = input("Podaj nazwe sklepu: ").strip()
                BillValidator.validate_shop(shop)
                break
            except InvalidBillDataError as error:
                print(f"Blad danych: {error}")

        while True:
            try:
                nip = input("Podaj NIP sklepu (10 cyfr): ").strip()
                BillValidator.validate_nip(nip)
                break
            except InvalidBillDataError as error:
                print(f"Blad danych: {error}")

        category = self.get_category_choice()

        while True:
            try:
                amount_text = input("Podaj kwote: ").strip()
                amount = float(amount_text)
                BillValidator.validate_amount(amount)
                break
            except ValueError:
                print("Blad danych: Kwota musi byc liczba.")
            except InvalidBillDataError as error:
                print(f"Blad danych: {error}")

        while True:
            try:
                description = input("Podaj opis: ").strip()
                BillValidator.validate_description(description)
                break
            except InvalidBillDataError as error:
                print(f"Blad danych: {error}")

        return date, shop, nip, category, amount, description