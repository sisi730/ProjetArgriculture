from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import SensorReading, AnomalyEvent, AgentRecommendation
from .serializers import SensorReadingSerializer, AnomalyEventSerializer, AgentRecommendationSerializer

@api_view(['POST'])
@permission_classes([AllowAny])  # Le simulateur n'aura pas de token au début
def ingest_sensor_reading(request):
    serializer = SensorReadingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_anomalies(request):
    anomalies = AnomalyEvent.objects.all().order_by('-timestamp')
    serializer = AnomalyEventSerializer(anomalies, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_recommendations(request):
    recommendations = AgentRecommendation.objects.all().order_by('-timestamp')
    serializer = AgentRecommendationSerializer(recommendations, many=True)
    return Response(serializer.data)
# Create your views here.
