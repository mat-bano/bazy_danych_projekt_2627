import csv
import random
import math

def write_to_csv(writer, vid, driv_perm, dtype, name, year, quantity, capacity, is_accessible):
    data = {
        "vehicle_id": vid,
        "driving_permissions": driv_perm,
        "type": dtype,
        "name": name,
        "year_of_production": year,
        "quantity": quantity,
        "capacity": capacity, 
        "is_accessible": is_accessible
    }
    writer.writerow(data)    

with open('vehicles.csv', 'w', newline='') as csvfile:
    fieldnames = ["vehicle_id", "driving_permissions", "type", "name", "year_of_production", "quantity", "capacity", "is_accessible"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    # ustawianie wartosci zmiennych
    bus_names = [
        "Solaris Urbino 12",
        "Solaris Urbino 18",
        "Mercedes-Benz Citaro",
        "Mercedes-Benz Citaro G",
        "MAN Lion's City 12",
        "MAN Lion's City 18",
        "Volvo 7900 Hybrid",
    ]
    tram_names = [
    "PESA Tramway",
    "Solaris Tramino",
    "Moderus Gamma",
    "Alstom Citadis",
]
    train_names = [
        "EN57AL",
        "Newag Impuls"
    ]

    #autobusy
    for i in range(1, 8):
        vid = i
        driv_perm = "bus"
        dtype = "autobus"
        name = bus_names[i-1]
        year = random.randint(1990, 2026)
        quantity = random.randint(5, 20)
        capacity = int(math.ceil( (random.randint(40, 80)) / 10.0)) * 10
        is_accessible = random.randint(0, 1)
        write_to_csv(writer, vid, driv_perm, dtype, name, year, quantity, capacity, is_accessible)

    #tramwaje
    for i in range(8, 12):
        vid = i
        driv_perm = "tram"
        dtype = "tramwaj"
        name = tram_names[i-8]
        year = random.randint(1970, 2015)
        quantity = random.randint(4, 10)
        capacity = int(math.ceil( (random.randint(40, 80)) / 10.0)) * 10
        is_accessible = random.randint(0, 1)
        write_to_csv(writer, vid, driv_perm, dtype, name, year, quantity, capacity, is_accessible)

    #pociagi
    for i in range(12, 14):
        vid = i
        driv_perm = "train"
        dtype = "pociąg"
        name = train_names[i-12]
        year = random.randint(1990, 2015)
        quantity = random.randint(4, 8)
        capacity = int(math.ceil( (random.randint(200, 360)) / 10.0)) * 10
        is_accessible = 1
        write_to_csv(writer, vid, driv_perm, dtype, name, year, quantity, capacity, is_accessible)
