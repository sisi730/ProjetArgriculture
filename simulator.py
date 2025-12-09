import requests
import time
import random
import math
from datetime import datetime

# CONFIGURATION
URL = "http://127.0.0.1:8000/api/sensor-readings/"
PLOT_ID = 1
INTERVAL = 15

print("SIMULATEUR DS2 2025-2026 - DÉMARRÉ !")
print("Envoi toutes les 15 secondes - Appuie sur Ctrl+C pour arrêter\n")

counter = 0
while True:
    counter += 1
    now = datetime.now()
    heure = now.hour + now.minute / 60.0

    # Données réalistes
    temp = 22 + 12 * math.sin((heure - 6) * math.pi / 12) + random.uniform(-3, 3)
    humidite = max(30, min(95, 75 - 1.1*(temp-20) + random.uniform(-10,10)))
    humidite_sol = 68
    if 6 <= heure < 7 or 18 <= heure < 19:
        humidite_sol += random.uniform(20, 30)
    humidite_sol -= 0.5 * abs(math.sin((heure - 14) * math.pi / 12)) * 15 + random.uniform(-5, 5)
    humidite_sol = max(15, min(90, humidite_sol))

    # Envoi normal
    for type_capteur, valeur in [("moisture", humidite_sol), ("temperature", temp), ("humidity", humidite)]:
        try:
            requests.post(URL, json={"plot": PLOT_ID, "sensor_type": type_capteur, "value": round(valeur, 2)})
            print(f"{now.strftime('%H:%M:%S')} | {type_capteur:11} | {round(valeur, 2):5} | Parcelle 1")
        except:
            print(f"{now.strftime('%H:%M:%S')} | ERREUR CONNEXION")

    # Anomalie toutes les ~6 minutes
    if counter % 24 == 0:
        print("\nANOMALIE INJECTÉE !!!\n")
        requests.post(URL, json={"plot": PLOT_ID, "sensor_type": "moisture", "value": round(humidite_sol - 30, 2)})

    time.sleep(INTERVAL)