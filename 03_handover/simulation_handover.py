"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Module 3 : Simulation de Handover
"""

import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import Dict

@dataclass
class ParametresReseau:
    inter_site_distance: float = 1500.0
    nombre_stations: int = 8
    frequence_hz: float = 3.5e9
    puissance_tx_dbm: float = 46.0
    hysteresis_db: float = 3.0
    time_to_trigger: float = 0.16
    seuil_rsrp_min: float = -110.0

def calculer_rsrp(distance: float, params: ParametresReseau) -> float:
    if distance < 10:
        distance = 10
    fspl = 20 * np.log10(distance) + 20 * np.log10(params.frequence_hz) - 147.55
    path_loss = fspl + 15
    rsrp = params.puissance_tx_dbm - path_loss
    rsrp += np.random.normal(0, 2)
    return rsrp

class SimulateurHandover:
    def __init__(self, vitesse_kmh: float, nom_classe: str, params: ParametresReseau = ParametresReseau()):
        self.vitesse_ms = vitesse_kmh / 3.6
        self.nom_classe = nom_classe
        self.params = params
        self.stations = np.arange(0, params.nombre_stations * params.inter_site_distance,
                                  params.inter_site_distance)
        self.station_servante = 0
        self.historique_ho = []
        self.historique_echec = []
        self.historique_pingpong = []
        self.rsrp_history = []
        self.temps_history = []

    def simuler(self, duree: float = 120.0, pas: float = 0.05):
        temps = np.arange(0, duree, pas)
        position = 0.0
        compteur_ttt = 0.0
        candidat = None
        derniere_station = 0

        for t in temps:
            position += self.vitesse_ms * pas

            rsrp_values = []
            for pos_bs in self.stations:
                dist = abs(position - pos_bs)
                rsrp_values.append(calculer_rsrp(dist, self.params))

            rsrp_servante = rsrp_values[self.station_servante]
            self.rsrp_history.append(rsrp_servante)
            self.temps_history.append(t)

            meilleure_rsrp = -999
            meilleure_idx = self.station_servante
            for i, rsrp in enumerate(rsrp_values):
                if i != self.station_servante and rsrp > meilleure_rsrp:
                    meilleure_rsrp = rsrp
                    meilleure_idx = i

            if meilleure_rsrp > (rsrp_servante + self.params.hysteresis_db):
                if candidat == meilleure_idx:
                    compteur_ttt += pas
                else:
                    candidat = meilleure_idx
                    compteur_ttt = 0.0

                if compteur_ttt >= self.params.time_to_trigger:
                    if meilleure_rsrp > self.params.seuil_rsrp_min:
                        self.historique_ho.append({
                            "temps": t, "de": self.station_servante,
                            "vers": meilleure_idx, "position": position
                        })
                        if meilleure_idx == derniere_station and len(self.historique_ho) > 1:
                            self.historique_pingpong.append(t)
                        derniere_station = self.station_servante
                        self.station_servante = meilleure_idx
                    else:
                        self.historique_echec.append(t)
                    candidat = None
                    compteur_ttt = 0.0
            else:
                candidat = None
                compteur_ttt = 0.0

        return self.get_statistiques()

    def get_statistiques(self) -> Dict:
        nb_ho = len(self.historique_ho)
        nb_echec = len(self.historique_echec)
        nb_pingpong = len(self.historique_pingpong)
        total = nb_ho + nb_echec
        taux_succes = (nb_ho / total * 100) if total > 0 else 100.0
        taux_pingpong = (nb_pingpong / nb_ho * 100) if nb_ho > 0 else 0.0

        return {
            "classe": self.nom_classe,
            "vitesse_kmh": self.vitesse_ms * 3.6,
            "nombre_handovers": nb_ho,
            "nombre_echecs": nb_echec,
            "nombre_pingpong": nb_pingpong,
            "taux_succes_%": round(taux_succes, 1),
            "taux_pingpong_%": round(taux_pingpong, 1),
            "rsrp_moyen": round(np.mean(self.rsrp_history), 1) if self.rsrp_history else 0
        }

def comparer_handover():
    classes = [("Piéton", 5), ("Véhicule", 90), ("TGV", 320)]
    resultats = []

    print("=" * 80)
    print(f"{'Classe':<12} {'Vitesse':<10} {'Handovers':<12} {'Échecs':<10} {'Succès %':<12} {'Ping-Pong %':<12}")
    print("=" * 80)

    for nom, vitesse in classes:
        sim = SimulateurHandover(vitesse_kmh=vitesse, nom_classe=nom)
        stats = sim.simuler(duree=180)
        resultats.append(stats)
        print(f"{stats['classe']:<12} {stats['vitesse_kmh']:<10.0f} "
              f"{stats['nombre_handovers']:<12} {stats['nombre_echecs']:<10} "
              f"{stats['taux_succes_%']:<12} {stats['taux_pingpong_%']:<12}")

    print("=" * 80)

    labels = [r["classe"] for r in resultats]
    handovers = [r["nombre_handovers"] for r in resultats]
    echecs = [r["nombre_echecs"] for r in resultats]

    x = np.arange(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    bars1 = ax.bar(x - width/2, handovers, width, label="Handovers réussis", color="#2E86AB")
    bars2 = ax.bar(x + width/2, echecs, width, label="Échecs de handover", color="#E94F37")

    ax.set_ylabel("Nombre d'événements")
    ax.set_title("Comparaison du Handover selon la classe de mobilité")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend()
    ax.grid(True, axis='y', alpha=0.3)

    for bar in bars1 + bars2:
        height = bar.get_height()
        ax.annotate(f'{int(height)}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig("comparaison_handover.png", dpi=150)
    plt.show()
    print("\nGraphique enregistré : comparaison_handover.png")
    return resultats

if __name__ == "__main__":
    print("\n=== MODULE 3 : SIMULATION DE HANDOVER ===\n")
    comparer_handover()
