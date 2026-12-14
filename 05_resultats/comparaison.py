"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Module 5 : Comparaison globale et synthèse des résultats
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# ============================================================
# DONNÉES RÉCAPITULATIVES (issues des modules précédents)
# ============================================================
# Ces valeurs sont représentatives des simulations des modules 1 à 4.
# Vous pourrez les remplacer par les vrais résultats de vos exécutions.

RESULTATS = {
    "Piéton": {
        "vitesse_kmh": 5,
        "doppler_hz_3.5GHz": 16,
        "nombre_handovers": 2,
        "taux_succes_ho": 100.0,
        "debit_mbps": 142.5,
        "latence_ms": 16.2,
        "packet_loss": 0.3,
        "score_qos": 94.5
    },
    "Véhicule": {
        "vitesse_kmh": 90,
        "doppler_hz_3.5GHz": 292,
        "nombre_handovers": 8,
        "taux_succes_ho": 96.0,
        "debit_mbps": 118.0,
        "latence_ms": 24.8,
        "packet_loss": 1.7,
        "score_qos": 78.2
    },
    "TGV": {
        "vitesse_kmh": 320,
        "doppler_hz_3.5GHz": 1037,
        "nombre_handovers": 22,
        "taux_succes_ho": 84.5,
        "debit_mbps": 79.0,
        "latence_ms": 41.5,
        "packet_loss": 4.8,
        "score_qos": 58.7
    }
}

# ============================================================
# AFFICHAGE TABLEAU RÉCAPITULATIF
# ============================================================
def afficher_tableau_global():
    print("\n" + "=" * 110)
    print(f"{'CLASSE':<12} {'Vitesse':<10} {'Doppler':<12} {'Handovers':<12} {'Succès HO':<12} "
          f"{'Débit':<12} {'Latence':<12} {'Perte':<10} {'Score QoS':<10}")
    print(f"{'':<12} {'(km/h)':<10} {'(Hz)':<12} {'':<12} {'(%)':<12} "
          f"{'(Mbps)':<12} {'(ms)':<12} {'(%)':<10} {'/100':<10}")
    print("=" * 110)

    for classe, data in RESULTATS.items():
        print(f"{classe:<12} {data['vitesse_kmh']:<10} {data['doppler_hz_3.5GHz']:<12} "
              f"{data['nombre_handovers']:<12} {data['taux_succes_ho']:<12} "
              f"{data['debit_mbps']:<12} {data['latence_ms']:<12} "
              f"{data['packet_loss']:<10} {data['score_qos']:<10}")

    print("=" * 110)


# ============================================================
# GRAPHIQUE DE SYNTHÈSE (Dashboard)
# ============================================================
def generer_dashboard():
    classes = list(RESULTATS.keys())
    couleurs = ["#27AE60", "#F39C12", "#E74C3C"]

    fig = plt.figure(figsize=(15, 10))
    gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.30)

    fig.suptitle("Synthèse Globale – Impact de la mobilité sur les performances 4G/5G",
                 fontsize=16, fontweight="bold", y=0.98)

    # 1. Doppler
    ax1 = fig.add_subplot(gs[0, 0])
    values = [RESULTATS[c]["doppler_hz_3.5GHz"] for c in classes]
    bars = ax1.bar(classes, values, color=couleurs)
    ax1.set_title("Décalage Doppler (3.5 GHz)")
    ax1.set_ylabel("Hz")
    ax1.grid(True, axis='y', alpha=0.3)
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20, f"{val}",
                 ha='center', fontsize=9)

    # 2. Nombre de Handovers
    ax2 = fig.add_subplot(gs[0, 1])
    values = [RESULTATS[c]["nombre_handovers"] for c in classes]
    bars = ax2.bar(classes, values, color=couleurs)
    ax2.set_title("Nombre de Handovers")
    ax2.set_ylabel("Nombre")
    ax2.grid(True, axis='y', alpha=0.3)
    for bar, val in zip(bars, values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.4, f"{val}",
                 ha='center', fontsize=9)

    # 3. Taux de succès Handover
    ax3 = fig.add_subplot(gs[0, 2])
    values = [RESULTATS[c]["taux_succes_ho"] for c in classes]
    bars = ax3.bar(classes, values, color=couleurs)
    ax3.set_title("Taux de succès Handover")
    ax3.set_ylabel("%")
    ax3.set_ylim(0, 110)
    ax3.grid(True, axis='y', alpha=0.3)
    for bar, val in zip(bars, values):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5, f"{val}%",
                 ha='center', fontsize=9)

    # 4. Débit moyen
    ax4 = fig.add_subplot(gs[1, 0])
    values = [RESULTATS[c]["debit_mbps"] for c in classes]
    bars = ax4.bar(classes, values, color=couleurs)
    ax4.set_title("Débit moyen")
    ax4.set_ylabel("Mbps")
    ax4.grid(True, axis='y', alpha=0.3)
    for bar, val in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f"{val}",
                 ha='center', fontsize=9)

    # 5. Latence + Packet Loss
    ax5 = fig.add_subplot(gs[1, 1])
    x = np.arange(len(classes))
    width = 0.35
    latence = [RESULTATS[c]["latence_ms"] for c in classes]
    perte = [RESULTATS[c]["packet_loss"] for c in classes]

    ax5.bar(x - width/2, latence, width, label="Latence (ms)", color="#3498DB")
    ax5.bar(x + width/2, perte, width, label="Perte (%)", color="#9B59B6")
    ax5.set_title("Latence et Perte de paquets")
    ax5.set_xticks(x)
    ax5.set_xticklabels(classes)
    ax5.legend(fontsize=8)
    ax5.grid(True, axis='y', alpha=0.3)

    # 6. Score QoS final
    ax6 = fig.add_subplot(gs[1, 2])
    values = [RESULTATS[c]["score_qos"] for c in classes]
    bars = ax6.bar(classes, values, color=couleurs)
    ax6.set_title("Score QoS Global")
    ax6.set_ylabel("Score / 100")
    ax6.set_ylim(0, 100)
    ax6.grid(True, axis='y', alpha=0.3)
    for bar, val in zip(bars, values):
        ax6.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5, f"{val}",
                 ha='center', fontweight="bold", fontsize=10)

    plt.savefig("dashboard_synthese_finale.png", dpi=160, bbox_inches="tight")
    plt.show()
    print("\nDashboard enregistré : dashboard_synthese_finale.png")


# ============================================================
# CONCLUSION AUTOMATIQUE
# ============================================================
def generer_conclusion():
    print("\n" + "=" * 70)
    print("CONCLUSION PRINCIPALE")
    print("=" * 70)
    print("""
• Le piéton bénéficie d’excellentes performances (faible Doppler, peu de handovers).
• Le véhicule subit une dégradation modérée mais acceptable.
• Le TGV (320 km/h) subit une forte dégradation :
    - Doppler élevé (> 1 kHz à 3.5 GHz)
    - Nombre de handovers beaucoup plus important
    - Baisse significative du débit et hausse de la latence et des pertes

→ Les mécanismes de handover classiques (A3 à paramètres fixes) 
  sont insuffisants pour la très haute mobilité.
→ Des paramètres adaptatifs selon la vitesse sont nécessaires 
  pour améliorer la robustesse des réseaux 5G en environnement ferroviaire.
""")
    print("=" * 70)


# ============================================================
# PROGRAMME PRINCIPAL DU MODULE
# ============================================================
if __name__ == "__main__":
    print("\n=== MODULE 5 : COMPARAISON GLOBALE ET SYNTHÈSE ===")
    afficher_tableau_global()
    generer_dashboard()
    generer_conclusion()
