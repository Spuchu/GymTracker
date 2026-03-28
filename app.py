import streamlit as st
import baza_danych
import wykresy
from datetime import datetime
import matplotlib.pyplot as plt

st.set_page_config(page_title="GymTracker Web", page_icon="🏋️‍♂️", layout="wide")

st.sidebar.title("🧭 Nawigacja")
wybor = st.sidebar.radio("Wybierz akcję:", ["Podgląd Bazy", "Dodaj Klienta", "Nowy Trening", "Pomiary Ciała", "Analiza Wykresów"])

baza = baza_danych.zaladuj_baze()

if wybor == "Podgląd Bazy":
    st.title("👥 Twoi Podopieczni")
    if not baza:
        st.warning("Baza jest pusta.")
    else:
        for k in baza:
            with st.expander(f"👤 {k['imie']}"):
                st.write(f"**Cel:** {k['cel']}")
                st.write(f"**Liczba treningów:** {len(k['treningi'])}")
                st.write(f"**Liczba pomiarów:** {len(k['pomiary'])}")

elif wybor == "Dodaj Klienta":
    st.title("🆕 Nowy Podopieczny")
    imie = st.text_input("Imię i Nazwisko")
    cel = st.text_input("Cel (np. Redukcja, Masa)")
    if st.button("Dodaj do systemu"):
        if imie and cel:
            baza_danych.dodaj_klienta(imie, cel)
            st.success(f"Pomyślnie dodano: {imie}")
            st.balloons() # Mały efekt specjalny ;)
        else:
            st.error("Uzupełnij dane!")
elif wybor == "Nowy Trening":
    st.title("🏋️‍♂️ Zapisz Trening")
    if not baza:
        st.error("Najpierw dodaj klienta!")
    else:
        lista_imion = [k['imie'] for k in baza]
        wybrany = st.selectbox("Podopieczny", lista_imion)
        cwiczenie = st.text_input("Nazwa ćwiczenia (np. Przysiad)")
        
        # Dynamiczne dodawanie serii
        ile_serii = st.number_input("Ile serii?", min_value=1, max_value=10, value=3)
        
        lista_serii = []
        cols = st.columns(2)
        for i in range(int(ile_serii)):
            with cols[0]:
                kg = st.number_input(f"Seria {i+1} - Ciężar (kg)", key=f"kg_{i}", format="%.1f")
            with cols[1]:
                reps = st.number_input(f"Seria {i+1} - Powtórzenia", key=f"reps_{i}", min_value=1)
            lista_serii.append({"kg": kg, "reps": reps})
            
        if st.button("Zapisz trening w bazie"):
            if cwiczenie:
                baza_danych.dodaj_wpis_treningowy(wybrany, cwiczenie, lista_serii)
                st.success(f"Trening {cwiczenie} zapisany dla {wybrany}!")
            else:
                st.error("Podaj nazwę ćwiczenia!")
elif wybor == "Pomiary Ciała":
    st.title("📏 Nowe Pomiary")
    if not baza:
        st.error("Najpierw dodaj klienta!")
    else:
        lista_imion = [k['imie'] for k in baza]
        wybrany = st.selectbox("Wybierz podopiecznego", lista_imion)
        
        # Robimy 2 kolumny, żeby formularz nie był za długi
        col1, col2 = st.columns(2)
        with col1:
            waga = st.number_input("Waga (kg)", format="%.1f")
            pas = st.number_input("Pas (cm)", format="%.1f")
            klatka = st.number_input("Klatka (cm)", format="%.1f")
            talia = st.number_input("Talia (cm)", format="%.1f")
        with col2:
            bP = st.number_input("Biceps Prawy (cm)", format="%.1f")
            bL = st.number_input("Biceps Lewy (cm)", format="%.1f")
            udo = st.number_input("Udo (cm)", format="%.1f")
            lydka = st.number_input("Łydka (cm)", format="%.1f")
            
        if st.button("Zapisz pomiary"):
            baza_danych.dodaj_pomiar_ciala(wybrany, waga, pas, klatka, talia, bP, bL, udo, lydka)
            st.success(f"Zapisano pomiary dla {wybrany}!")

elif wybor == "Analiza Wykresów":
    st.title("📈 Analiza Progresu")
    if not baza:
        st.error("Baza jest pusta!")
    else:
        lista_imion = [k['imie'] for k in baza]
        wybrany = st.selectbox("Wybierz klienta do analizy", lista_imion)
        klient = next(k for k in baza if k['imie'] == wybrany)
        
        tab1, tab2 = st.tabs(["💪 Siła", "📏 Sylwetka"])
        
        with tab1:
            st.write("### Wykres progresu siłowego")
            plt.clf() # CZYŚCIMY pamięć wykresu (Clear Figure)
            wykresy.generuj_wykres_progresu(klient)
            st.pyplot(plt.gcf())
            
        with tab2:
            st.write("### Raport sylwetkowy")
            plt.clf() # CZYŚCIMY
            wykresy.generuj_wykres_pomiarow(klient)
            st.pyplot(plt.gcf())