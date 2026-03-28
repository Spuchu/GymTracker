import json
import os
from datetime import datetime

DB_FILE = "klienci_data.json"

def zaladuj_baze():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def zapisz_baze(dane):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(dane, f, indent=4, ensure_ascii=False)

def dodaj_klienta(imie, cel):
    baza = zaladuj_baze()
    nowy_klient = {
        "imie": imie,
        "cel": cel,
        "pomiary": [],
        "treningi": []
    }
    baza.append(nowy_klient)
    zapisz_baze(baza)
    print(f"\n✅ Dodano klienta: {imie}!")



def dodaj_wpis_treningowy(imie_klienta, cwiczenie, serie_dane):
    """
    serie_dane - to teraz lista słowników, np. [{"kg": 80, "reps": 10}, {"kg": 85, "reps": 8}]
    """
    baza = zaladuj_baze()
    znaleziono = False
    data_dzis = datetime.now().strftime("%Y-%m-%d")

    for klient in baza:
        if klient["imie"].lower() == imie_klienta.lower():
            nowy_trening = {
                "data": data_dzis,
                "cwiczenie": cwiczenie,
                "serie": serie_dane 
            }
            klient["treningi"].append(nowy_trening)
            znaleziono = True
            break
    
    if znaleziono:
        zapisz_baze(baza)
        print(f"\n✅ Zapisano trening ({cwiczenie}) dla {imie_klienta}!")

def dodaj_pomiar_ciala(imie_klienta, waga, pas, klatka, talia, bicepsP, bicepsL, udo, lydka):
    baza = zaladuj_baze()
    znaleziono = False
    data_dzis = datetime.now().strftime("%Y-%m-%d")

    for klient in baza:
        if klient["imie"].lower() == imie_klienta.lower():
            nowy_pomiar = {
                "data": data_dzis,
                "waga": waga,
                "pas": pas,
                "klatka": klatka,
                "talia": talia,
                "bicepsP": bicepsP,
                "bicepsL": bicepsL,
                "udo": udo,
                "lydka": lydka
            }
            klient["pomiary"].append(nowy_pomiar)
            znaleziono = True
            break
    
    if znaleziono:
        zapisz_baze(baza)
        print(f"\n✅ Pomiary dla {imie_klienta} zapisane!")
    else:
        print("\n❌ Nie znaleziono klienta.")