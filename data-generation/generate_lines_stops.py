"""Generuje dane testowe do bazy komunikacji miejskiej i zapisuje je do plików CSV (jeden na tabelę)."""
import csv
import random

random.seed(42)

STOP_NAMES = [
    "Dworzec Główny", "Rynek", "Ratusz", "Szpital Miejski", "Park Miejski",
    "Stadion", "Uniwersytet", "Politechnika", "Galeria Handlowa", "Cmentarz Komunalny",
    "Plac Wolności", "Plac Kościuszki", "Teatr", "Filharmonia", "Basen",
    "Zajezdnia", "Osiedle Słoneczne", "Osiedle Zielone", "Osiedle Kwiatowe", "Kościół",
    "Poczta Główna", "Urząd Skarbowy", "Szkoła Podstawowa nr 3", "Liceum", "Biblioteka",
    "Targowisko", "Most Kolejowy", "Rondo Solidarności", "Huta", "Elektrownia",
    "Strefa Przemysłowa", "Lotnisko", "Las Miejski", "Zalew", "Nowa Wieś",
    "Stara Wieś", "Pętla Wschód", "Pętla Zachód", "Działki", "Gaj",
]
N_STOPS = len(STOP_NAMES)

STREETS = [
    "Mickiewicza", "Słowackiego", "Kościuszki", "Piłsudskiego", "Długa", "Krótka",
    "Polna", "Leśna", "Kolejowa", "Szkolna", "Ogrodowa", "Lipowa", "Sienkiewicza",
    "Jana Pawła II", "3 Maja", "Grunwaldzka", "Wojska Polskiego", "Przemysłowa",
]

# (typ, zakres numerów, ile linii, szansa że linia jest nocna)
LINE_TYPES = [
    ("tramwaj", range(1, 100), 6, 0.0),
    ("autobus", range(100, 200), 12, 0.25),
    ("kolej", range(1001, 1101), 2, 0.0),
]


def generate_stops():
    rows = []
    for i, name in enumerate(STOP_NAMES, start=1):
        zone = "B" if i > N_STOPS * 3 // 4 else "A"  # ostatnia ćwiartka listy to przedmieścia
        on_request = random.random() < (0.5 if zone == "B" else 0.1)  # na przedmieściach częściej
        rows.append((i, name, random.choice(STREETS), zone, on_request))
    return rows


def generate_lines():
    rows = []
    for type_, numbers, count, night_chance in LINE_TYPES:
        for number in sorted(random.sample(numbers, count)):
            first, last = random.sample(range(1, N_STOPS + 1), 2)  # dwa różne przystanki
            nightly = random.random() < night_chance
            rows.append((len(rows) + 1, number, type_, first, last, nightly))
    return rows


def save_csv(filename, columns, rows):
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows([str(v).lower() if isinstance(v, bool) else v for v in r] for r in rows)


stops = generate_stops()
lines = generate_lines()

stop_ids = {r[0] for r in stops}
assert all(r[3] in ("A", "B") for r in stops), "strefa musi być A lub B"
assert len({r[1] for r in lines}) == len(lines), "numery linii muszą być unikalne"
assert all(r[3] != r[4] for r in lines), "pierwszy i ostatni przystanek muszą się różnić"
assert all(r[3] in stop_ids and r[4] in stop_ids for r in lines), "linia wskazuje nieistniejący przystanek"

save_csv("stops.csv", ["stop_id", "stop_name", "street", "zone", "on_request"], stops)
save_csv("lines.csv", ["line_id", "line_number", "type", "first_stop_id", "last_stop_id", "is_nightly"], lines)

print(f"Zapisano {len(stops)} przystanków do stops.csv i {len(lines)} linii do lines.csv")
