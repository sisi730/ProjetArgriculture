from django.db import models
from django.contrib.auth.models import User


class FarmProfile(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    size_hectares = models.DecimalField(max_digits=10, decimal_places=2)
    crop_type = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.owner.username})"


class FieldPlot(models.Model):
    farm = models.ForeignKey(FarmProfile, on_delete=models.CASCADE, related_name='plots')
    name = models.CharField(max_length=100)
    crop_variety = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class SensorReading(models.Model):
    SENSOR_TYPES = [
        ('moisture', 'Soil Moisture'),
        ('temperature', 'Air Temperature'),
        ('humidity', 'Air Humidity'),
    ]
    
    plot = models.ForeignKey(FieldPlot, on_delete=models.CASCADE, related_name='readings')
    timestamp = models.DateTimeField(auto_now_add=True)
    sensor_type = models.CharField(max_length=20, choices=SENSOR_TYPES)
    value = models.FloatField()
    source = models.CharField(max_length=50, default='simulator')

    def __str__(self):
        return f"{self.sensor_type} {self.value} at {self.timestamp}"


class AnomalyEvent(models.Model):
    plot = models.ForeignKey(FieldPlot, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    anomaly_type = models.CharField(max_length=100)
    severity = models.CharField(max_length=20, default='medium')
    model_confidence = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.anomaly_type} on {self.plot} at {self.timestamp}"


class AgentRecommendation(models.Model):
    anomaly_event = models.OneToOneField(AnomalyEvent, on_delete=models.CASCADE)
    recommended_action = models.TextField()
    explanation_text = models.TextField()
    confidence = models.CharField(max_length=20, default='high')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Recommendation for {self.anomaly_event}"