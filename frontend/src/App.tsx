import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { Container, Typography, Paper, Grid, Alert, Chip, Box, Card, CardContent, CircularProgress } from '@mui/material';
import AgricultureIcon from '@mui/icons-material/Agriculture';
import WaterDropIcon from '@mui/icons-material/WaterDrop';
import DeviceThermostatIcon from '@mui/icons-material/DeviceThermostat';
import OpacityIcon from '@mui/icons-material/Opacity';
import WarningAmberIcon from '@mui/icons-material/WarningAmber';

function App() {
  const [readings, setReadings] = useState<any[]>([]);
  const [anomalies, setAnomalies] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzY1NzIxNzkwLCJpYXQiOjE3NjU3MTgxOTAsImp0aSI6IjAyYmE1OTE0NWYxNDQzZTliMmVkOTU3YTE5NTBmZGE3IiwidXNlcl9pZCI6IjEifQ.1snPDp255bFNzrOKwIcodH0fhD9lN-eMofhJWv9PZxc"; // Ton token frais

  useEffect(() => {
    const fetchData = async () => {
      try {
        const headers = { Authorization: `Bearer ${TOKEN}` };
        const [r1, r2] = await Promise.all([
          axios.get('http://127.0.0.1:8000/api/latest-data/', { headers }),
          axios.get('http://127.0.0.1:8000/api/anomalies-list/', { headers })
        ]);
        setReadings(r1.data);
        setAnomalies(r2.data);
      } catch (err) {
        console.log("Mode démo – Backend non connecté");
        setReadings([
          { type: "moisture", value: 68.5 },
          { type: "temperature", value: 24.3 },
          { type: "humidity", value: 58.1 }
        ]);
        setAnomalies([
          { type: "Chute brutale d'humidité", severity: "high", recommendation: "Vérifiez immédiatement le système d'irrigation", timestamp: "2025-12-14T10:10:00Z" }
        ]);
      }
      setLoading(false);
    };

    fetchData();
    const interval = setInterval(fetchData, 10000);
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" height="100vh" sx={{ background: '#1e3c72' }}>
        <CircularProgress size={80} color="inherit" />
        <Typography ml={3} variant="h5" color="white">Chargement du dashboard AgriSmart...</Typography>
      </Box>
    );
  }

  const lastMoisture = readings.find(r => r.type === "moisture")?.value?.toFixed(1) || "N/A";
  const lastTemp = readings.find(r => r.type === "temperature")?.value?.toFixed(1) || "N/A";
  const lastHumidity = readings.find(r => r.type === "humidity")?.value?.toFixed(1) || "N/A";

  return (
    <Container maxWidth="xl" sx={{ py: 4, minHeight: '100vh', background: 'linear-gradient(135deg, #1e3c72 0%, #2a5298 100%)', color: 'white' }}>
      <Box textAlign="center" mb={6}>
        <AgricultureIcon sx={{ fontSize: 100, color: '#90caf9' }} />
        <Typography variant="h2" fontWeight="bold">AgriSmart ISG 2025-2026</Typography>
        <Typography variant="h5">Système de Surveillance IA – Siwar – 3BI</Typography>
      </Box>

      <Grid container spacing={4}>
        <Grid item xs={12} sm={6} md={4} component="div">
          <Card sx={{ background: 'rgba(255,255,255,0.15)', color: 'white', textAlign: 'center' }}>
            <CardContent>
              <WaterDropIcon sx={{ fontSize: 70 }} />
              <Typography variant="h3">{lastMoisture}%</Typography>
              <Typography variant="h6">Humidité du sol</Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={4} component="div">
          <Card sx={{ background: 'rgba(255,255,255,0.15)', color: 'white', textAlign: 'center' }}>
            <CardContent>
              <DeviceThermostatIcon sx={{ fontSize: 70, color: '#ff7961' }} />
              <Typography variant="h3">{lastTemp}°C</Typography>
              <Typography variant="h6">Température</Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={4} component="div">
          <Card sx={{ background: 'rgba(255,255,255,0.15)', color: 'white', textAlign: 'center' }}>
            <CardContent>
              <OpacityIcon sx={{ fontSize: 70, color: '#81c784' }} />
              <Typography variant="h3">{lastHumidity}%</Typography>
              <Typography variant="h6">Humidité air</Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Grid container spacing={4} sx={{ mt: 4 }}>
        <Grid item xs={12} component="div">
          <Paper sx={{ p: 4, background: 'rgba(255,255,255,0.95)', color: 'black' }}>
            <Typography variant="h4" gutterBottom color="error">
              <WarningAmberIcon sx={{ verticalAlign: 'middle', mr: 1 }} />
              Alertes & Recommandations IA
            </Typography>
            {anomalies.length === 0 ? (
              <Alert severity="success" sx={{ fontSize: '1.3rem' }}>
                Tout va bien ! Aucune anomalie détectée.
              </Alert>
            ) : (
              anomalies.slice(0, 6).map((a, i) => (
                <Alert key={i} severity={a.severity === "high" ? "error" : "warning"} sx={{ mb: 2 }}>
                  <strong>{a.type || a.anomaly_type}</strong><br/>
                  {new Date(a.timestamp).toLocaleString('fr-FR')}<br/>
                  <Chip label={a.recommendation || a.recommended_action} color="primary" sx={{ mt: 1, fontWeight: 'bold' }} />
                </Alert>
              ))
            )}
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
}

export default App;