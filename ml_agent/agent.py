from core.models import AnomalyEvent, AgentRecommendation
from django.utils import timezone
from datetime import timedelta   # ← AJOUTÉ

def generate_recommendation(anomaly_event):
    
    recent_readings = anomaly_event.plot.readings.filter(
        timestamp__gte=anomaly_event.timestamp - timedelta(minutes=10),
        sensor_type='moisture'
    )
    moisture_low = any(r.value < 45 for r in recent_readings)

    if moisture_low:
        action = "Vérifiez immédiatement le système d'irrigation"
        explanation = "Chute brutale de l'humidité du sol détectée (< 45%). Risque de stress hydrique sévère pour les cultures."
    else:
        action = "Surveillez la parcelle dans les prochaines heures"
        explanation = "Anomalie détectée dans les données capteurs. Pas d’action urgente pour le moment."

    AgentRecommendation.objects.create(
        anomaly_event=anomaly_event,
        recommended_action=action,
        explanation_text=explanation,
        confidence="high"
    )