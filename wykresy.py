import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Ustawiamy styl "modern" na starcie
sns.set_theme(style="whitegrid", palette="muted")

def generuj_wykres_progresu(klient):
    if not klient["treningi"]:
        return
    
    progres = {}
    for t in klient["treningi"]:
        cw = t["cwiczenie"]
        data = datetime.strptime(t["data"], "%Y-%m-%d")
        ciezary_z_serii = [s["kg"] for s in t["serie"]]
        max_ciezar = max(ciezary_z_serii)
        
        if cw not in progres:
            progres[cw] = []
        progres[cw].append((data, max_ciezar))

    fig, ax = plt.subplots(figsize=(10, 5))
    
    for cwiczenie, dane in progres.items():
        dane.sort(key=lambda x: x[0])
        daty = [d[0] for d in dane]
        ciezary = [d[1] for d in dane]
        
        # Używamy seaborn do rysowania ładniejszej linii
        sns.lineplot(x=daty, y=ciezary, marker='o', markersize=8, linewidth=3, label=cwiczenie, ax=ax)

    ax.set_title(f"PROGRES SIŁOWY: {klient['imie'].upper()}", fontsize=14, fontweight='bold', pad=20)
    ax.set_ylabel("Ciężar (kg)", fontsize=10)
    ax.set_xlabel("Data treningu", fontsize=10)
    plt.xticks(rotation=45)
    plt.legend(frameon=True, facecolor='white', shadow=True)
    if len(daty) > 1:
        ax.set_xlim(min(daty), max(daty)) # Ustawia sztywno granice od pierwszego do ostatniego pomiaru
    plt.tight_layout()

def generuj_wykres_pomiarow(klient):
    if not klient["pomiary"] or len(klient["pomiary"]) < 1:
        return

    pomiary = sorted(klient["pomiary"], key=lambda x: datetime.strptime(x["data"], "%Y-%m-%d"))
    daty = [datetime.strptime(p["data"], "%Y-%m-%d") for p in pomiary]

    parametry = [
        ("waga", "Waga (kg)", "#3498db"), ("pas", "Pas (cm)", "#e74c3c"), 
        ("klatka", "Klatka (cm)", "#2ecc71"), ("talia", "Talia (cm)", "#f1c40f"),
        ("bicepsP", "Biceps P (cm)", "#9b59b6"), ("bicepsL", "Biceps L (cm)", "#8e44ad"),
        ("udo", "Udo (cm)", "#e67e22"), ("lydka", "Łydka (cm)", "#16a085")
    ]

    fig, axes = plt.subplots(4, 2, figsize=(12, 16))
    fig.patch.set_facecolor('#f8f9fa') # Bardzo jasny szary tło
    axes_flat = axes.flatten()

    for i, (klucz, etykieta, kolor) in enumerate(parametry):
        ax = axes_flat[i]
        wartosci = [p[klucz] for p in pomiary]
        
        # Rysujemy obszar pod linią (fill_between) dla lepszego efektu
        ax.plot(daty, wartosci, marker='o', color=kolor, linewidth=2, markersize=5)
        ax.fill_between(daty, wartosci, color=kolor, alpha=0.1)
        
        if len(wartosci) >= 2:
            diff = wartosci[-1] - wartosci[-2]
            kolor_tekstu = "green" if (diff > 0 and klucz != "pas") else "red"
            ax.set_title(f"{etykieta} ({diff:+.1f})", fontsize=11, fontweight='bold', color='#2c3e50')
        else:
            ax.set_title(etykieta, fontsize=11, fontweight='bold')
            
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.tick_params(labelsize=8)

    plt.gcf().autofmt_xdate()
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])