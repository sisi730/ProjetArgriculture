# core/admin.py
from django.contrib import admin
from .models import FarmProfile, FieldPlot, SensorReading, AnomalyEvent, AgentRecommendation

@admin.register(FarmProfile)
class FarmProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'location', 'size_hectares', 'crop_type')
    search_fields = ('name', 'owner__username')

@admin.register(FieldPlot)
class FieldPlotAdmin(admin.ModelAdmin):
    list_display = ('name', 'farm', 'crop_variety')
    list_filter = ('farm',)

@admin.register(SensorReading)
class SensorReadingAdmin(admin.ModelAdmin):
    list_display = ('plot', 'sensor_type', 'value', 'timestamp')
    list_filter = ('sensor_type', 'plot')
    search_fields = ('plot__name',)
    readonly_fields = ('timestamp',)

@admin.register(AnomalyEvent)
class AnomalyEventAdmin(admin.ModelAdmin):
    list_display = ('plot', 'anomaly_type', 'severity', 'timestamp')
    list_filter = ('severity', 'anomaly_type')

@admin.register(AgentRecommendation)
class AgentRecommendationAdmin(admin.ModelAdmin):
    list_display = ('anomaly_event', 'recommended_action', 'timestamp')
    readonly_fields = ('timestamp',)
# Register your models here.
