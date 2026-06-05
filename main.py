from analyzer import BillAnalyzer
from categories import Category
from exceptions import InvalidBillDataError
from json_storage import JsonStorage
from storage import BillStorage
from report_generator import ReportGenerator
from menu import Menu


json_storage = JsonStorage("data/bills.json")
report_generator = ReportGenerator("data/report.txt")
menu = Menu()


def print_single_bill(bill, title):
    display_description = bill.description if bill.description.strip() != "" else "brak"

    print(f"\n{title}")
    print(f"Data: {bill.date}")
    print(f"Sklep: {bill.shop}")
    print(f"NIP: {bill.nip}")
    print(f"Kategoria: {bill.category.value}")
    print(f"Kwota: {bill.amount:.2f} zl")
    print(f"Opis: {display_description}")

def print_bills(bills):
    if len(bills) == 0:
        print("Brak rachunkow.")
        return

    for index, bill in enumerate(bills, start=1):
        print_single_bill(bill, f"Rachunek #{index}")

def print_analysis(analyzer):
    if analyzer.is_empty():
        print("Brak rachunkow do analizy.")
        return

    print("\n=== ANALIZA RACHUNKOW ===")

    print(f"Suma wydatkow: {analyzer.total_amount():.2f} zl")
    print(f"Srednia kwota rachunku: {analyzer.average_amount():.2f} zl")

    most_expensive = analyzer.most_expensive_bill()
    print("\nNajdrozszy rachunek:")
    print_bills([most_expensive])

    cheapest = analyzer.cheapest_bill()
    print("\nNajtanszy rachunek:")
    print_bills([cheapest])

    print("\nSuma wedlug kategorii:")
    totals_by_category = analyzer.total_by_category()

    for category, total in totals_by_category.items():
        print(f"- {category}: {total:.2f} zl")

    print("\nStatystyki kategorii:")
    category_stats = analyzer.category_statistics()

    for category, stats in category_stats.items():
        print(
            f"- {category}: "
            f"liczba={stats['count']}, "
            f"suma={stats['total']:.2f} zl, "
            f"srednia={stats['average']:.2f} zl"
        )

    print("\nLiczba rachunkow wedlug kategorii:")
    counts = analyzer.count_by_category()

    for category, count in counts.items():
        print(f"- {category}: {count}")

def print_suspicious_bills(analyzer):
    suspicious_bills = analyzer.suspicious_bills()

    if len(suspicious_bills) == 0:
        print("Brak podejrzanych rachunkow.")
        return

    print("\n=== PODEJRZANE RACHUNKI ===")

    for index, item in enumerate(suspicious_bills, start=1):
        bill = item["bill"]
        reasons = item["reasons"]

        print_single_bill(bill, f"Podejrzany rachunek #{index}")
        print("Powody:")

        for reason in reasons:
            print(f"- {reason}")


while True:
    loaded_bills = json_storage.load_bills()
    analyzer = BillAnalyzer(loaded_bills)

    menu.show_main_menu()
    choice = menu.get_choice()

    if choice == "1":
        try:
            date, shop, nip, category, amount, description = menu.get_bill_data_from_user()

            storage = BillStorage()
            storage.bills = json_storage.load_bills()

            storage.add_bill(
                date=date,
                shop=shop,
                nip=nip,
                category=category,
                amount=amount,
                description=description
            )

            json_storage.save_bills(storage.get_all_bills())

            print("Rachunek zostal dodany i zapisany.")

        except InvalidBillDataError as error:
            print(f"Blad danych: {error}")

    elif choice == "2":
        print("\nWszystkie rachunki:")
        print_bills(loaded_bills)



    elif choice == "3":
        print_analysis(analyzer)

    elif choice == "4":
        category = menu.get_category_choice()
        bills = analyzer.bills_by_category(category)

        print(f"\nRachunki z kategorii: {category.value}")
        print_bills(bills)

    elif choice == "5":
        shop_name = input("Podaj nazwe sklepu: ").strip()
        bills = analyzer.bills_by_shop(shop_name)

        print(f"\nRachunki ze sklepu: {shop_name}")
        print_bills(bills)

    elif choice == "6":
        try:
            amount = float(input("Podaj minimalna kwote: "))
            bills = analyzer.bills_greater_than(amount)

            print(f"\nRachunki wieksze niz {amount} zl:")
            print_bills(bills)

        except ValueError:
            print("Kwota musi byc liczba.")


    elif choice == "7":
        print_suspicious_bills(analyzer)

    elif choice == "8":
        report_generator.generate_txt_report(analyzer)
        print(f"Raport zostal zapisany do pliku {report_generator.file_path}")

    elif choice == "9":
        loaded_bills = json_storage.load_bills()

        if len(loaded_bills) == 0:
            print("Brak rachunkow do usuniecia.")
        else:
            print("\nWybierz rachunek do usuniecia:")
            print_bills(loaded_bills)

            try:
                bill_number = int(input("\nPodaj numer rachunku: "))
                index = bill_number - 1

                storage = BillStorage()
                storage.bills = loaded_bills

                removed = storage.remove_bill_by_index(index)

                if removed:
                    json_storage.save_bills(storage.get_all_bills())
                    print("Rachunek zostal usuniety.")
                else:
                    print("Niepoprawny numer rachunku.")

            except ValueError:
                print("Numer rachunku musi byc liczba.")

    elif choice == "0":
        print("Zamykanie programu.")
        break

    else:
        print("Niepoprawna opcja.")