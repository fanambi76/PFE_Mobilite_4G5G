"""
PFE - Mobilité des utilisateurs et performances 4G/5G
Fichier principal - Point d'entrée du projet
"""

import sys
import os

def menu():
    print("\n" + "=" * 65)
    print("   PFE – Impact de la mobilité sur les réseaux 4G/5G")
    print("   Licence 3 – Réseaux et Télécommunications Informatique")
    print("=" * 65)
    print("1. Module 1 – Calcul de l’effet Doppler")
    print("2. Module 2 – Modèles de mobilité")
    print("3. Module 3 – Simulation de Handover")
    print("4. Module 4 – Évaluation de la QoS")
    print("5. Module 5 – Comparaison globale + Synthèse")
    print("0. Quitter")
    print("=" * 65)

    choix = input("\nVotre choix : ").strip()

    base_dir = os.path.dirname(os.path.abspath(__file__))

    if choix == "1":
        script = os.path.join(base_dir, "01_doppler", "calcul_doppler.py")
        os.system(f'python "{script}"')
    elif choix == "2":
        script = os.path.join(base_dir, "02_mobilite", "modeles_mobilite.py")
        os.system(f'python "{script}"')
    elif choix == "3":
        script = os.path.join(base_dir, "03_handover", "simulation_handover.py")
        os.system(f'python "{script}"')
    elif choix == "4":
        script = os.path.join(base_dir, "04_qos", "evaluation_qos.py")
        os.system(f'python "{script}"')
    elif choix == "5":
        script = os.path.join(base_dir, "05_resultats", "comparaison.py")
        os.system(f'python "{script}"')
    elif choix == "0":
        print("Au revoir.")
        sys.exit()
    else:
        print("Choix invalide.")

if __name__ == "__main__":
    while True:
        menu()
        print("\n")
        cont = input("Revenir au menu ? (o/n) : ").strip().lower()
        if cont != "o":
            break
