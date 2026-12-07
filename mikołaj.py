import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# --- KONFIGURACJA STRONY STREAMLIT ---
st.set_page_config(page_title="Generator Świętego Mikołaja", layout="centered")
st.title("🎅 Kreator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego!")

# --- PANEL BOCZNY (KONTROLKI) ---
st.sidebar.header("Ustawienia Mikołaja")

# 1. Zmiana tekstu nad Mikołajem
tytul_tekst = st.sidebar.text_input("Tekst nad Mikołajem", "Święty Mikołaj z workiem prezentów")

# 2. Kolor stroju
kolor_stroju = st.sidebar.color_picker("Kolor stroju", "#FF0000")  # Domyślnie czerwony

# 3. Rozmiar worka (mnożnik wielkości)
worek_skala = st.sidebar.slider("Rozmiar worka", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

# 4. Rozmiar brzucha
brzuch_radius = st.sidebar.slider("Rozmiar brzucha (promień)", min_value=1.0, max_value=2.2, value=1.6, step=0.1)

# 5. Wybór stylu brody (Nowa opcja!)
styl_brody = st.sidebar.selectbox(
    "Styl brody",
    ["Standardowa", "Spiczasta", "Pełna (gęsta)", "Minimalistyczna"]
)

# 6. Rozmiar elementów brody
broda_radius = st.sidebar.slider("Rozmiar elementów brody", min_value=0.3, max_value=0.9, value=0.6, step=0.05)

# 7. Kolor tła
tlo_kolor = st.sidebar.color_picker("Kolor tła", "#ADD8E6")  # Domyślnie Jasnoniebieski

# --- GENEROWANIE RYSUNKU MATPLOTLIB ---
fig, ax = plt.subplots(figsize=(8, 10))
ax.set_facecolor(tlo_kolor)
fig.patch.set_facecolor(tlo_kolor)

# --- 1. WOREK Z PREZENTAMI (skalowany) ---
worek_szerokosc_dol = 2.2 * worek_skala
worek_wysokosc_dol = 1.8 * worek_skala
worek_szerokosc_gora = 1.0 * worek_skala
worek_wysokosc_gora = 0.7 * worek_skala

worek_dol = patches.Ellipse((-1.7, -2.1), width=worek_szerokosc_dol, height=worek_wysokosc_dol, color='saddlebrown', zorder=1)
worek_gora = patches.Ellipse((-1.4, -1.3), width=worek_szerokosc_gora, height=worek_wysokosc_gora, color='saddlebrown', zorder=1)
ax.add_patch(worek_dol)
ax.add_patch(worek_gora)

# --- 2. NOGI I BUTY ---
noga_lewa = patches.Rectangle((-0.6, -3.6), width=0.4, height=0.5, color=kolor_stroju, zorder=0.9)
but_lewy = patches.Ellipse((-0.4, -3.6), width=0.6, height=0.3, color='black', zorder=1.1)
noga_prawa = patches.Rectangle((0.2, -3.6), width=0.4, height=0.5, color=kolor_stroju, zorder=0.9)
but_prawy = patches.Ellipse((0.4, -3.6), width=0.6, height=0.3, color='black', zorder=1.1)
ax.add_patch(noga_lewa)
ax.add_patch(but_lewy)
ax.add_patch(noga_prawa)
ax.add_patch(but_prawy)

# --- 3. OKRĄGŁY BRZUCH (skalowany) ---
brzuch = patches.Circle((0, -1.8), radius=brzuch_radius, color=kolor_stroju, zorder=1)
ax.add_patch(brzuch)

# Pas automatycznie dopasowuje szerokość do rozmiaru brzucha
szerokosc_pasa = brzuch_radius * 1.775
pas = patches.Rectangle((-szerokosc_pasa/2, -2.5), width=szerokosc_pasa, height=0.35, color='black', zorder=1.5)
ax.add_patch(pas)

klamra_zew = patches.Rectangle((-0.3, -2.55), width=0.6, height=0.45, color='gold', zorder=1.6)
klamra_wew = patches.Rectangle((-0.15, -2.45), width=0.3, height=0.25, color='black', zorder=1.7)
ax.add_patch(klamra_zew)
ax.add_patch(klamra_wew)

# --- 4. RĘCE I RĘKAWICZKI ---
reka_lewa = patches.Ellipse((-1.6, -1.45), width=1.8, height=0.4, angle=20, color=kolor_stroju, zorder=1.5)
mankiet_lewy = patches.Ellipse((-2.4, -1.72), width=0.3, height=0.2, angle=20, color='white', zorder=1.6)
rekawiczka_lewa = patches.Circle((-2.52, -1.76), radius=0.15, color='green', zorder=1.5)

reka_prawa = patches.Ellipse((1.6, -1.25), width=1.8, height=0.4, angle=-20, color=kolor_stroju, zorder=1.5)
mankiet_prawy = patches.Ellipse((2.4, -1.52), width=0.3, height=0.2, angle=-20, color='white', zorder=1.6)
rekawiczka_prawa = patches.Circle((2.52, -1.56), radius=0.15, color='green', zorder=1.5)

ax.add_patch(reka_lewa)
ax.add_patch(mankiet_lewy)
ax.add_patch(rekawiczka_lewa)
ax.add_patch(reka_prawa)
ax.add_patch(mankiet_prawy)
ax.add_patch(rekawiczka_prawa)

# --- 5. TWARZ I BRODA ---
twarz = patches.Circle((0, 0), radius=1.5, color='#ffdbac', zorder=2)
ax.add_patch(twarz)

# Definiowanie układu punktów dla różnych stylów brody
if styl_brody == "Standardowa":
    beard_positions = [
        (-1.2, -0.6), (-0.8, -1.1), (-0.3, -1.4), (0.3, -1.4), (0.8, -1.1), (1.2, -0.6),
        (-0.9, -0.3), (-0.5, -0.8), (0, -1.1), (0.5, -0.8), (0.9, -0.3),
        (-0.5, -0.3), (0, -0.6), (0.5, -0.3)
    ]
elif styl_brody == "Spiczasta":
    # Broda zwężająca się ku dołowi
    beard_positions = [
        (-1.2, -0.5), (-0.9, -0.9), (-0.5, -1.3), (0, -1.8), (0.5, -1.3), (0.9, -0.9), (1.2, -0.5),
        (-0.7, -0.5), (-0.3, -1.0), (0, -1.4), (0.3, -1.0), (0.7, -0.5),
        (-0.3, -0.4), (0, -0.8), (0.3, -0.4)
    ]
elif styl_brody == "Pełna (gęsta)":
    # Bardzo szeroka, obszerna broda
    beard_positions = [
        (-1.4, -0.4), (-1.2, -0.9), (-0.8, -1.3), (-0.3, -1.5), (0.3, -1.5), (0.8, -1.3), (1.2, -0.9), (1.4, -0.4),
        (-1.0, -0.5), (-0.6, -1.0), (-0.1, -1.2), (0.1, -1.2), (0.6, -1.0), (1.0, -0.5),
        (-0.7, -0.2), (-0.3, -0.6), (0, -0.8), (0.3, -0.6), (0.7, -0.2),
        (-1.3, -0.1), (1.3, -0.1)
    ]
else:  # Minimalistyczna
    # Tylko kilka małych punktów na dole twarzy
    beard_positions = [
        (-0.5, -0.8), (0, -1.0), (0.5, -0.8),
        (-0.3, -0.5), (0, -0.6), (0.3, -0.5)
    ]

for pos in beard_positions:
    broda_part = patches.Circle(pos, radius=broda_radius, color='white', zorder=3)
    ax.add_patch(broda_part)

was_lewy = patches.Ellipse((-0.4, -0.2), width=0.9, height=0.4, angle=-15, color='white', zorder=5)
was_prawy = patches.Ellipse((0.4, -0.2), width=0.9, height=0.4, angle=15, color='white', zorder=5)
ax.add_patch(was_lewy)
ax.add_patch(was_prawy)

nos = patches.Ellipse((0, -0.1), width=0.4, height=0.3, color='red', zorder=6)
ax.add_patch(nos)

oko_lewe = patches.Circle((-0.5, 0.3), radius=0.12, color='black', zorder=4)
oko_prawe = patches.Circle((0.5, 0.3), radius=0.12, color='black', zorder=4)
blysk_lewy = patches.Circle((-0.46, 0.34), radius=0.03, color='white', zorder=5)
blysk_prawy = patches.Circle((0.54, 0.34), radius=0.03, color='white', zorder=5)
ax.add_patch(oko_lewe)
ax.add_patch(oko_prawe)
ax.add_patch(blysk_lewy)
ax.add_patch(blysk_prawy)

brw_lewa = patches.Ellipse((-0.5, 0.55), width=0.4, height=0.15, angle=10, color='white', zorder=4)
brw_prawa = patches.Ellipse((0.5, 0.55), width=0.4, height=0.15, angle=-10, color='white', zorder=4)
ax.add_patch(brw_lewa)
ax.add_patch(brw_prawa)

czapka_trojkat = patches.Polygon([[-1.4, 0.8], [1.4, 0.8], [0, 2.8]], color=kolor_stroju, zorder=4)
ax.add_patch(czapka_trojkat)

futerko = patches.Rectangle((-1.5, 0.6), width=3, height=0.35, color='white', zorder=5)
ax.add_patch(futerko)

pompon = patches.Circle((0, 2.9), radius=0.25, color='white', zorder=5)
ax.add_patch(pompon)

# Ustawienia wykresu
ax.set_xlim(-3.2, 3.0)
ax.set_ylim(-4.2, 3.5)
ax.set_aspect('equal')
ax.axis('off')

plt.title(tytul_tekst, color='red', fontsize=18, fontweight='bold', pad=10)

# Pokazanie wykresu w Streamlit
st.pyplot(fig)
