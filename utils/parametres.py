"""
Paramètres communs du projet PFE Mobilité 4G/5G
"""

# Vitesses des classes de mobilité (km/h)
VITESSE_PIETON = 5
VITESSE_VEHICULE = 90
VITESSE_TGV = 320

# Fréquences porteuses (Hz)
FREQ_4G = 2.6e9
FREQ_5G = 3.5e9
FREQ_MMWAVE = 28e9

# Constantes physiques
C = 3e8  # Vitesse de la lumière (m/s)

# Paramètres réseau (handover)
INTER_SITE_DISTANCE = 1500      # mètres
HYSTERESIS_DB = 3.0
TIME_TO_TRIGGER = 0.16          # secondes (160 ms)
SEUIL_RSRP_MIN = -110           # dBm

# Paramètres QoS
DEBIT_MAX_MBPS = 150.0
LATENCE_BASE_MS = 15.0
DURÉE_INTERRUPTION_HO_MS = 40.0
