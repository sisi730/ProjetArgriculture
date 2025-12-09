from django.urls import path
from . import views

urlpatterns = [
    path('api/sensor-readings/', views.ingest_sensor_reading, name='ingest-reading'),
    path('api/anomalies/', views.list_anomalies, name='list-anomalies'),
    path('api/recommendations/', views.list_recommendations, name='list-recommendations'),
]