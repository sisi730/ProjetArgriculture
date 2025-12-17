from core.models import SensorReading, AnomalyEvent
from django.utils import timezone
from datetime import timedelta
import numpy as np
from sklearn.ensemble import IsolationForest

def detect_anomaly():
   
    readings = SensorReading.objects.filter(
        plot_id=1,
        sensor_type='moisture'
    ).order_by('-timestamp')[:150]

    if len(readings) < 30:
        return

    values = [r.value for r in readings[::-1]]  # ordre chronologique
    data = np.array(values).reshape(-1, 1)

    model = IsolationForest(contamination=0.1, random_state=42)
    predictions = model.fit_predict(data)

    
    for i, pred in enumerate(predictions):
        if pred == -1:
            reading = readings[::-1][i]
            # Évite les doublons
            if not AnomalyEvent.objects.filter(
                plot=reading.plot,
                timestamp__gte=reading.timestamp - timedelta(minutes=5)
            ).exists():
                AnomalyEvent.objects.create(
                    plot=reading.plot,
                    anomaly_type="Chute brutale d'humidité du sol",
                    severity="high" if reading.value < 40 else "medium",
                    model_confidence=0.85
                )