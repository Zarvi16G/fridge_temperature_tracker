from django.shortcuts import render
from rest_framework import generics
from .models import Device, Reading, TemperatureAlert
from .serializers import DeviceSerializer, ReadingSerializer, TemperatureAlertSerializer

# --- API Views ---

class DeviceListCreate(generics.ListCreateAPIView):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer

class ReadingListCreate(generics.ListCreateAPIView):
    serializer_class = ReadingSerializer

    def get_queryset(self):
        queryset = Reading.objects.all().order_by('-timestamp')
        device_id = self.request.query_params.get('device_id')
        if device_id:
            queryset = queryset.filter(device_id=device_id)
        return queryset

class TemperatureAlertList(generics.ListAPIView):
    queryset = TemperatureAlert.objects.all().order_by('-timestamp')
    serializer_class = TemperatureAlertSerializer

# --- Dashboard View ---

def dashboard(request):
    """
    Renders the main dashboard for fridge monitoring.
    """
    return render(request, 'tracker/dashboard.html')