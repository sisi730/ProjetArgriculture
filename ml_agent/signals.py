
from django.db.models.signals import post_save
from django.dispatch import receiver
from core.models import SensorReading, AnomalyEvent
from .anomaly_detector import detect_anomaly
from .agent import generate_recommendation
import threading

@receiver(post_save, sender=SensorReading)
def check_for_anomaly(sender, instance, created, **kwargs):
    if created and instance.plot_id == 1:
        
        threading.Thread(target=detect_anomaly, daemon=True).start()

@receiver(post_save, sender=AnomalyEvent)
def trigger_agent(sender, instance, created, **kwargs):
    if created:
        threading.Thread(target=generate_recommendation, args=(instance,), daemon=True).start()