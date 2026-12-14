# PFE – Impact de la mobilité des utilisateurs sur les performances des réseaux 4G/5G

**Titre :**  
Étude et simulation de l’impact de la mobilité des utilisateurs (piétons, véhicules, trains à grande vitesse) sur les performances des réseaux 4G/5G : effet Doppler, handover et qualité de service

**Niveau :** Licence 3 – Réseaux et Télécommunications Informatique

---

## Structure du projet

```text
PFE_Mobilite_4G5G/
│
├── 01_doppler/
│   └── calcul_doppler.py          # Calcul de l'effet Doppler
│
├── 02_mobilite/
│   └── modeles_mobilite.py        # Modèles de mobilité (Piéton, Véhicule, TGV)
│
├── 03_handover/
│   └── simulation_handover.py     # Simulation de handover (événement A3)
│
├── 04_qos/
│   └── evaluation_qos.py          # Évaluation de la Qualité de Service
│
├── 05_resultats/
│   └── comparaison.py             # Synthèse globale et dashboard
│
├── utils/
│   └── parametres.py              # Paramètres communs
│
├── main.py                        # Point d'entrée
└── README.md
```

---

## Prérequis

```bash
pip install numpy matplotlib
```

---

## Lancement

### Option 1 – Menu interactif
```bash
python main.py
```

### Option 2 – Lancer un module individuellement
```bash
python 01_doppler/calcul_doppler.py
python 02_mobilite/modeles_mobilite.py
python 03_handover/simulation_handover.py
python 04_qos/evaluation_qos.py
python 05_resultats/comparaison.py
```

---

## Modules

| Module | Description |
|--------|-------------|
| 1 | Calcul du décalage Doppler selon la vitesse et la fréquence |
| 2 | Génération de trajectoires pour Piéton, Véhicule et TGV |
| 3 | Simulation de handover basée sur l’événement A3 |
| 4 | Évaluation des indicateurs de QoS (débit, latence, perte, score) |
| 5 | Tableau récapitulatif + Dashboard de synthèse + Conclusion |

---

## Auteur
Fanambi

Licence 3  
Réseaux et Télécommunications Informatique
