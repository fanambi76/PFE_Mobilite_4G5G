"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Module 2 : Modèles de mobilité
"""

import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass

@dataclass
class ParametresSimulation:
    duree: float = 60.0
    pas_temps: float = 0.1
    position_initiale: float = 0.0

class ModeleMobilite:
    def __init__(self, nom: str, vitesse_kmh: float, params: ParametresSimulation):
        self.nom = nom
        self.vitesse_ms = vitesse_kmh / 3.6
        self.params = params
        self.temps = np.arange(0, params.duree + params.pas_temps, params.pas_temps)
        self.positions = None
        self.vitesses = None

    def generer_trajectoire(self):
        raise NotImplementedError

class Pieton(ModeleMobilite):
    def __init__(self, params: ParametresSimulation = ParametresSimulation()):
        super().__init__("Piéton", vitesse_kmh=5, params=params)

    def generer_trajectoire(self):
        bruit = np.random.normal(0, 0.3, len(self.temps))
        self.vitesses = np.clip(self.vitesse_ms + bruit, 0.5, 2.5)
        self.positions = self.params.position_initiale + np.cumsum(self.vitesses) * self.params.pas_temps
        return self.temps, self.positions, self.vitesses

class Vehicule(ModeleMobilite):
    def __init__(self, params: ParametresSimulation = ParametresSimulation()):
        super().__init__("Véhicule", vitesse_kmh=90, params=params)

    def generer_trajectoire(self):
        n = len(self.temps)
        self.vitesses = np.ones(n) * self.vitesse_ms

        for i in range(0, n, 150):
            fin_acc = min(i + 40, n)
            self.vitesses[i:fin_acc] = np.linspace(
                self.vitesses[i-1] if i > 0 else self.vitesse_ms,
                self.vitesse_ms * 1.15, fin_acc - i)
            debut_frein = fin_acc
            fin_frein = min(debut_frein + 30, n)
            if debut_frein < n:
                self.vitesses[debut_frein:fin_frein] = np.linspace(
                    self.vitesses[debut_frein-1], self.vitesse_ms * 0.75, fin_frein - debut_frein)

        self.vitesses = np.clip(self.vitesses, 10, 40)
        self.positions = self.params.position_initiale + np.cumsum(self.vitesses) * self.params.pas_temps
        return self.temps, self.positions, self.vitesses

class TGV(ModeleMobilite):
    def __init__(self, params: ParametresSimulation = ParametresSimulation()):
        super().__init__("TGV", vitesse_kmh=320, params=params)

    def generer_trajectoire(self):
        bruit = np.random.normal(0, 0.8, len(self.temps))
        self.vitesses = np.clip(self.vitesse_ms + bruit, 85, 95)
        self.positions = self.params.position_initiale + np.cumsum(self.vitesses) * self.params.pas_temps
        return self.temps, self.positions, self.vitesses

def comparer_mobilites(duree: float = 60.0):
    params = ParametresSimulation(duree=duree)

    pieton = Pieton(params)
    vehicule = Vehicule(params)
    tgv = TGV(params)

    pieton.generer_trajectoire()
    vehicule.generer_trajectoire()
    tgv.generer_trajectoire()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    ax1.plot(pieton.temps, pieton.positions / 1000, label="Piéton", color="green", linewidth=2)
    ax1.plot(vehicule.temps, vehicule.positions / 1000, label="Véhicule", color="orange", linewidth=2)
    ax1.plot(tgv.temps, tgv.positions / 1000, label="TGV", color="red", linewidth=2)
    ax1.set_ylabel("Position (km)")
    ax1.set_title("Évolution de la position des utilisateurs")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(pieton.temps, pieton.vitesses * 3.6, label="Piéton", color="green", linewidth=2)
    ax2.plot(vehicule.temps, vehicule.vitesses * 3.6, label="Véhicule", color="orange", linewidth=2)
    ax2.plot(tgv.temps, tgv.vitesses * 3.6, label="TGV", color="red", linewidth=2)
    ax2.set_xlabel("Temps (s)")
    ax2.set_ylabel("Vitesse (km/h)")
    ax2.set_title("Évolution de la vitesse")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("comparaison_mobilites.png", dpi=150)
    plt.show()
    print("Graphique enregistré : comparaison_mobilites.png")

    print("\n=== RÉSUMÉ DES VITESSES MOYENNES ===")
    print(f"Piéton   : {np.mean(pieton.vitesses)*3.6:.1f} km/h")
    print(f"Véhicule : {np.mean(vehicule.vitesses)*3.6:.1f} km/h")
    print(f"TGV      : {np.mean(tgv.vitesses)*3.6:.1f} km/h")

if __name__ == "__main__":
    print("=== MODULE 2 : MODÈLES DE MOBILITÉ ===\n")
    comparer_mobilites(duree=60)
