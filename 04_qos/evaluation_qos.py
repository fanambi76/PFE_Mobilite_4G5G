"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Module 4 : Évaluation de la Qualité de Service (QoS)
"""

import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import Dict

@dataclass
class ParametresQoS:
    debit_max_mbps: float = 150.0
    latence_base_ms: float = 15.0
    duree_interruption_ho_ms: float = 40.0

def impact_doppler(vitesse_kmh: float, frequence_ghz: float = 3.5) -> float:
    v_ms = vitesse_kmh / 3.6
    fd = (v_ms / 3e8) * (frequence_ghz * 1e9)

    if fd < 50:
        return 1.0
    elif fd < 300:
        return 0.95
    elif fd < 700:
        return 0.85
    elif fd < 1200:
        return 0.70
    else:
        return 0.55

def evaluer_qos(nom_classe: str, vitesse_kmh: float,
                nombre_handovers: int, duree_sim_s: float = 180.0,
                params: ParametresQoS = ParametresQoS()) -> Dict:

    facteur_doppler = impact_doppler(vitesse_kmh)
    debit_moyen = params.debit_max_mbps * facteur_doppler
    perte_ho = min(0.15, nombre_handovers * 0.008)
    debit_moyen *= (1 - perte_ho)

    latence = params.latence_base_ms + (vitesse_kmh / 50) * 1.5
    latence += (nombre_handovers * params.duree_interruption_ho_ms) / (duree_sim_s * 10)
    latence = round(latence, 1)

    packet_loss = 0.1 + (1 - facteur_doppler) * 2.5 + nombre_handovers * 0.12
    packet_loss = min(round(packet_loss, 2), 8.0)

    jitter = round(2.0 + (vitesse_kmh / 100) * 1.8 + nombre_handovers * 0.4, 1)

    score_debit = min(100, (debit_moyen / params.debit_max_mbps) * 100)
    score_latence = max(0, 100 - (latence - 10) * 2)
    score_perte = max(0, 100 - packet_loss * 12)
    score_global = round(0.45 * score_debit + 0.30 * score_latence + 0.25 * score_perte, 1)

    return {
        "classe": nom_classe,
        "vitesse_kmh": vitesse_kmh,
        "debit_moyen_mbps": round(debit_moyen, 1),
        "latence_ms": latence,
        "packet_loss_%": packet_loss,
        "jitter_ms": jitter,
        "score_qos": score_global,
        "facteur_doppler": round(facteur_doppler, 2)
    }

def comparer_qos():
    donnees = [
        {"nom": "Piéton",   "vitesse": 5,   "handovers": 2},
        {"nom": "Véhicule", "vitesse": 90,  "handovers": 8},
        {"nom": "TGV",      "vitesse": 320, "handovers": 22}
    ]

    resultats = []
    print("=" * 95)
    print(f"{'Classe':<10} {'Vitesse':<9} {'Débit (Mbps)':<14} {'Latence (ms)':<14} "
          f"{'Perte (%)':<12} {'Jitter (ms)':<12} {'Score QoS':<10}")
    print("=" * 95)

    for d in donnees:
        res = evaluer_qos(d["nom"], d["vitesse"], d["handovers"])
        resultats.append(res)
        print(f"{res['classe']:<10} {res['vitesse_kmh']:<9} {res['debit_moyen_mbps']:<14} "
              f"{res['latence_ms']:<14} {res['packet_loss_%']:<12} "
              f"{res['jitter_ms']:<12} {res['score_qos']:<10}")

    print("=" * 95)

    labels = [r["classe"] for r in resultats]
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    fig.suptitle("Évaluation de la Qualité de Service selon la mobilité", fontsize=15, fontweight="bold")

    axes[0, 0].bar(labels, [r["debit_moyen_mbps"] for r in resultats], color=["#27AE60", "#F39C12", "#E74C3C"])
    axes[0, 0].set_ylabel("Débit moyen (Mbps)")
    axes[0, 0].set_title("Débit moyen")
    axes[0, 0].grid(True, axis='y', alpha=0.3)

    axes[0, 1].bar(labels, [r["latence_ms"] for r in resultats], color=["#27AE60", "#F39C12", "#E74C3C"])
    axes[0, 1].set_ylabel("Latence (ms)")
    axes[0, 1].set_title("Latence moyenne")
    axes[0, 1].grid(True, axis='y', alpha=0.3)

    axes[1, 0].bar(labels, [r["packet_loss_%"] for r in resultats], color=["#27AE60", "#F39C12", "#E74C3C"])
    axes[1, 0].set_ylabel("Taux de perte (%)")
    axes[1, 0].set_title("Taux de perte de paquets")
    axes[1, 0].grid(True, axis='y', alpha=0.3)

    bars = axes[1, 1].bar(labels, [r["score_qos"] for r in resultats], color=["#27AE60", "#F39C12", "#E74C3C"])
    axes[1, 1].set_ylabel("Score / 100")
    axes[1, 1].set_title("Score QoS global")
    axes[1, 1].set_ylim(0, 100)
    axes[1, 1].grid(True, axis='y', alpha=0.3)

    for bar, res in zip(bars, resultats):
        axes[1, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                        f"{res['score_qos']}", ha='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig("evaluation_qos.png", dpi=150)
    plt.show()
    print("\nGraphique enregistré : evaluation_qos.png")
    return resultats

if __name__ == "__main__":
    print("\n=== MODULE 4 : ÉVALUATION DE LA QUALITÉ DE SERVICE (QoS) ===\n")
    comparer_qos()
