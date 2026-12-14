"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Module 1 : Calcul de l'effet Doppler
"""

import math
import matplotlib.pyplot as plt

# ============================================================
# CONSTANTES
# ============================================================
C = 3e8  # Vitesse de la lumière (m/s)

FREQUENCES = {
    "4G (2.6 GHz)": 2.6e9,
    "5G (3.5 GHz)": 3.5e9,
    "5G (28 GHz - mmWave)": 28e9
}

CLASSES_MOBILITE = {
    "Piéton": {"vitesse_kmh": 5, "couleur": "green"},
    "Véhicule": {"vitesse_kmh": 90, "couleur": "orange"},
    "TGV": {"vitesse_kmh": 320, "couleur": "red"}
}

# ============================================================
# FONCTIONS
# ============================================================
def kmh_to_ms(vitesse_kmh: float) -> float:
    return vitesse_kmh / 3.6

def calcul_doppler_max(vitesse_ms: float, frequence_hz: float) -> float:
    """fd = (v / c) * fc  (θ = 0°)"""
    return (vitesse_ms / C) * frequence_hz

def afficher_resultats():
    print("=" * 75)
    print(f"{'Classe':<12} {'Vitesse':<12} {'Fréquence':<22} {'Doppler max (Hz)':<18}")
    print("=" * 75)

    for nom_classe, info in CLASSES_MOBILITE.items():
        v_ms = kmh_to_ms(info["vitesse_kmh"])
        for nom_freq, fc in FREQUENCES.items():
            fd = calcul_doppler_max(v_ms, fc)
            print(f"{nom_classe:<12} {info['vitesse_kmh']:>3} km/h     {nom_freq:<22} {fd:>10.1f} Hz")
        print("-" * 75)

def tracer_doppler():
    vitesses_kmh = list(range(0, 351, 10))

    plt.figure(figsize=(10, 6))

    for nom_freq, fc in FREQUENCES.items():
        dopplers = [calcul_doppler_max(kmh_to_ms(v), fc) for v in vitesses_kmh]
        plt.plot(vitesses_kmh, dopplers, label=nom_freq, linewidth=2)

    for nom, info in CLASSES_MOBILITE.items():
        v = info["vitesse_kmh"]
        for nom_freq, fc in FREQUENCES.items():
            fd = calcul_doppler_max(kmh_to_ms(v), fc)
            plt.scatter(v, fd, color=info["couleur"], s=80, zorder=5)
        plt.axvline(x=v, color=info["couleur"], linestyle="--", alpha=0.4)
        plt.text(v + 3, 50, nom, color=info["couleur"], fontweight="bold")

    plt.title("Effet Doppler en fonction de la vitesse de l'utilisateur", fontsize=14)
    plt.xlabel("Vitesse (km/h)", fontsize=12)
    plt.ylabel("Décalage Doppler maximum (Hz)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("doppler_vs_vitesse.png", dpi=150)
    plt.show()
    print("\nGraphique enregistré sous : doppler_vs_vitesse.png")

# ============================================================
if __name__ == "__main__":
    print("\n=== CALCUL DE L'EFFET DOPPLER ===\n")
    afficher_resultats()
    print("\nGénération du graphique...")
    tracer_doppler()
