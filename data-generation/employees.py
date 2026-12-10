import random
import csv
from faker import Faker

fake = Faker("pl_PL")

plik_wyjsciowy = "employees.csv"

liczba_kierownikow = 10
liczba_pracownikow = 50 #kierowcy, motorniczy


LINIE = [
    (1, "tramwaj"),
    (2, "tramwaj"),
    (101, "autobus"),
    (102, "autobus"),
    (103, "autobus"),
    (104, "autobus"),
    (1001, "pociag")
]

def generuj_csv():
    wiersze = []
    aktualne_eid = 1

    # 1. Generowanie kierowników (brak przypisanej linii i brak przełożonego)
    kierownicy_ids = []
    for _ in range(liczba_kierownikow):
        wiersze.append({
            "eid": aktualne_eid,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "raports_to": None,
            "driving_permissions": None,
        })
        kierownicy_ids.append(aktualne_eid)
        aktualne_eid += 1

    uprawnienia_mapa = {
        "autobus": "bus",
        "tramwaj": "tram",
        "pociag": "train"
    }

    for _ in range(liczba_pracownikow):
        _, typ_linii = random.choice(LINIE)
        wiersze.append({
            "eid": aktualne_eid,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "raports_to": random.choice(kierownicy_ids),
            "driving_permissions": uprawnienia_mapa[typ_linii],
        })
        aktualne_eid += 1

    kolumny = ["eid", "first_name", "last_name", "raports_to", "driving_permissions"]

    with open(plik_wyjsciowy, mode="w", newline="", encoding="utf-8") as plik:
        writer = csv.DictWriter(plik, fieldnames=kolumny)
        writer.writeheader()
        writer.writerows(wiersze)


if __name__ == "__main__":
    generuj_csv()