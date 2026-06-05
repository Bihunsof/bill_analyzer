from pathlib import Path


class ReportGenerator:
    def __init__(self, file_path):
        self.file_path = file_path

    def generate_txt_report(self, analyzer):
        Path(self.file_path).parent.mkdir(parents=True, exist_ok=True)

        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("BILL ANALYZER REPORT\n")
            file.write("====================\n\n")

            if analyzer.is_empty():
                file.write("Brak rachunkow do analizy.\n")
                return

            file.write(f"Suma wydatkow: {round(analyzer.total_amount(), 2)} zl\n")
            file.write(f"Srednia kwota rachunku: {round(analyzer.average_amount(), 2)} zl\n\n")

            most_expensive = analyzer.most_expensive_bill()
            file.write("Najdrozszy rachunek:\n")
            file.write(f"- Sklep: {most_expensive.shop}\n")
            file.write(f"- Kwota: {most_expensive.amount} zl\n")
            file.write(f"- Data: {most_expensive.date}\n\n")

            cheapest = analyzer.cheapest_bill()
            file.write("Najtanszy rachunek:\n")
            file.write(f"- Sklep: {cheapest.shop}\n")
            file.write(f"- Kwota: {cheapest.amount} zl\n")
            file.write(f"- Data: {cheapest.date}\n\n")

            file.write("Suma wedlug kategorii:\n")

            for category, total in analyzer.total_by_category().items():
                file.write(f"- {category}: {round(total, 2)} zl\n")

            file.write("\nStatystyki kategorii:\n")

            for category, stats in analyzer.category_statistics().items():
                file.write(
                    f"- {category}: liczba={stats['count']}, "
                    f"suma={round(stats['total'], 2)} zl, "
                    f"srednia={round(stats['average'], 2)} zl\n"
                )

            file.write("\nPodejrzane rachunki:\n")
            suspicious_bills = analyzer.suspicious_bills()

            if len(suspicious_bills) == 0:
                file.write("Brak podejrzanych rachunkow.\n")
            else:
                for item in suspicious_bills:
                    bill = item["bill"]

                    file.write(
                        f"- {bill.date}, {bill.shop}, "
                        f"{bill.amount} zl, {bill.category.value}\n"
                    )

                    for reason in item["reasons"]:
                        file.write(f"  Powod: {reason}\n")