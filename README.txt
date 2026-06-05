BILL ANALYZER
=============

1. Opis projektu
----------------
Program sluzy do analizy recznie napisanych faktur, przyjmuje pliki w formacie JSON,
odczytuje je i zapisuje, takze robi raport w pliku TXT czytelnym dla czlowieka,
obluga w terminalu


2. Glowne funkcji
--------------------------
Program umozliwia:

- dodawanie nowego rachunku,
- sprawdzanie poprawnosci danych rachunku,
- zapis rachunkow do pliku JSON,
- odczyt rachunków z pliku JSON,
- wyswietlanie wszystkich rachunkow,
- analize wydatkow,
- wyszukiwanie rachunkow po kategorii,
- wyszukiwanie rachunkow po sklepie,
- wyszukiwanie rachunków wiekszych niz podana kwota,
- wykrywanie podejrzanych rachunkow,
- usuwanie rachunkow,
- eksport raportu do pliku TXT.


3. Kategorie rachunkow
----------------------
Kategorie są okreslone z gory w pliku categories.py.

Dostepne kategorie:

1. jedzenie
2. zdrowie
3. transport
4. dom
5. edukacja
6. rozrywka
7. rachunki
8. ubrania
9. inne

Użytkownik wybiera kategorię przez podanie numeru z menu.


4. Struktura projektu
---------------------

bill_analyzer/
├── analyzer.py
├── categories.py
├── decorators.py
├── exceptions.py
├── json_storage.py
├── main.py
├── menu.py
├── models.py
├── report_generator.py
├── storage.py
└── data/
    ├── bills.json
    └── report.txt


5. Opis plikow
---------------
main.py
    Glowny plik projektu, petla menu

models.py
    klasa Bill ktora reprezentuje jeden rachunek

categories.py
    Enumy

validators.py
    BillValidator odpowiadajacy za walidacje

exceptions.py
    wlasny wyjatek

storage.py
    Przechowuje, dodaje i usuwa rachunki

json_storage.py
    zapis i odczyt JSON

analyzer.py
    Logika analizy rachunkow

report_generator.py
    Eksportuje dane do pliku TXT w czytelny dla czlowieka sposov

menu.py
    menu

decorators.py
    Wlasny dekorator logow


6. Dane rachunku
----------------
Kazdy rachunek zawiera nastepujace dane:

- data,
- nazwa sklepu,
- NIP sklepu,
- kategoria,
- kwota,
- opis.

Przyklad rachunku zapisany w JSON:

{
    "date": "2026-06-03",
    "shop": "Biedronka",
    "nip": "1234567890",
    "category": "jedzenie",
    "amount": 84.5,
    "description": "zakupy spozywcze"
}


7. Walidacja danych
-------------------
Program sprawdza poprawnosc danych przed dodaniem rachunku.

Sprawdzane sa:

- format daty YYYY-MM-DD,
- czy data naprawde istnieje,
- czy nazwa sklepu nie jest pusta,
- czy NIP sklada sie dokladnie z 10 cyfr,
- czy kategoria jest poprawna,
- czy kwota jest liczba wieksza od 0,
- czy opis ma mniej niz 100 znakow

Jezeli dane bledne natychmiast informuje o tym i prosi wprowadzic dane do pola ponownie,
nie wywala programu i nie resetuje wprowadzone dane a tylko ta linijke


8. Zapis i odczyt danych
------------------------
Rachunki sa zapisywane w pliku:

data/bills.json

Program przy starcie i przy wykonywaniu operacji wczytuje dane z JSON. Po dodaniu albo usunieciu rachunku zapisuje aktualna liste rachunkow z powrotem do pliku.

Uzyty with do poprawnego open i close


9. Analiza rachunkow
--------------------
Program potrafi policzyc:

- sume wszystkich wydatkow,
- srednia kwote rachunku,
- najdrozszy rachunek,
- najtanszy rachunek,
- sume wydatkow wedlug kategorii,
- statystyki kategorii,
- liczbe rachunkow wedlug kategorii.


10. Podejrzane rachunki
-----------------------
Program wykrywa podejrzane rachunki na podstawie nastepujacych regul:

- jego kwota jest ponad 2 razy wieksza niz srednia,
- opis rachunku jest pusty.

Dla kazdego podejrzanego rachunku program pokazuje powod dla czego zostal zaklasyfikowany jako podejrzany


11. Eksport raportu
-------------------
Na zadanie eksportuje dane do pliku txt

data/report.txt

Raport zawiera podsumowanie wydatkow, najdrozszy i najtanszy rachunek,
sumy wedlug kategorii, statystyki kategorii oraz podejrzane rachunki.



12. Jak uruchomic program
-------------------------

Uruchomic i wybierac opcji z menu