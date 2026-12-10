import csv
import random
from datetime import datetime, timedelta

PLIK_LINES = "lines.csv"
PLIK_STOPS = "stops.csv"
PLIK_TRIPS = "trips.csv"
PLIK_DEPARTURES = "departures.csv"

KURSY_NA_LINIE = 6  # liczba kursów (w obie strony) dla każdej linii


def wczytaj_dane():
    with open(PLIK_LINES, mode="r", encoding="utf-8") as f:
        linie = list(csv.DictReader(f))

    with open(PLIK_STOPS, mode="r", encoding="utf-8") as f:
        przystanki_ids = [int(row["stop_id"]) for row in csv.DictReader(f)]

    return linie, przystanki_ids


def zbuduj_trase(first_stop, last_stop, wszystkie_przystanki):
    """Tworzy stałą listę przystanków dla linii od first_stop do last_stop."""
    kandydaci = [s for s in wszystkie_przystanki if s not in (first_stop, last_stop)]
    liczba_posrednich = random.randint(4, 8)
    posrednie = random.sample(kandydaci, k=min(liczba_posrednich, len(kandydaci)))
    return [first_stop] + posrednie + [last_stop]


def generuj_trips_i_departures():
    random.seed(42)  # powtarzalne trasy
    linie, wszystkie_przystanki = wczytaj_dane()

    trips_wiersze = []
    departures_wiersze = []

    aktualne_trip_id = 1
    aktualne_dep_id = 1

    for linia in linie:
        line_id = int(linia["line_id"])
        first_stop = int(linia["first_stop_id"])
        last_stop = int(linia["last_stop_id"])
        czy_nocna = linia["is_nightly"].strip().lower() == "true"

        trasa_tam = zbuduj_trase(first_stop, last_stop, wszystkie_przystanki)
        trasa_powrot = list(reversed(trasa_tam))

        for nr_kursu in range(KURSY_NA_LINIE):
            # Parzyste kursy jadą w kierunku last_stop, nieparzyste wracają do first_stop
            if nr_kursu % 2 == 0:
                trasa = trasa_tam
                kierunek_stop_id = last_stop
            else:
                trasa = trasa_powrot
                kierunek_stop_id = first_stop

            trips_wiersze.append({
                "trip_id": aktualne_trip_id,
                "line_id": line_id,
                "last_stop_id": kierunek_stop_id,
            })

            # Wybór godziny startu kursu
            if czy_nocna:
                godzina = random.choice([23, 0, 1, 2, 3, 4])
            else:
                godzina = random.randint(5, 22)
            minuta = random.choice([0, 10, 15, 20, 30, 40, 45, 50])
            czas_odjazdu = datetime(2026, 1, 1, godzina, minuta, 0)

            # Generowanie odjazdów dla kolejnych przystanków na trasie
            for seq, stop_id in enumerate(trasa, start=1):
                departures_wiersze.append({
                    "dep_id": aktualne_dep_id,
                    "trip_id": aktualne_trip_id,
                    "stop_id": stop_id,
                    "departure_time": czas_odjazdu.strftime("%H:%M:%S"),
                    "stop_sequence": seq,
                })
                aktualne_dep_id += 1
                # Przejazd do kolejnego przystanku zajmuje 2–4 minuty
                czas_odjazdu += timedelta(minutes=random.randint(2, 4))

            aktualne_trip_id += 1

    # Zapis trips.csv
    with open(PLIK_TRIPS, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["trip_id", "line_id", "last_stop_id"])
        writer.writeheader()
        writer.writerows(trips_wiersze)

    # Zapis departures.csv
    with open(PLIK_DEPARTURES, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["dep_id", "trip_id", "stop_id", "departure_time", "stop_sequence"]
        )
        writer.writeheader()
        writer.writerows(departures_wiersze)

    print(f"Zapisano {len(trips_wiersze)} kursów do {PLIK_TRIPS}.")
    print(f"Zapisano {len(departures_wiersze)} odjazdów do {PLIK_DEPARTURES}.")


if __name__ == "__main__":
    generuj_trips_i_departures()