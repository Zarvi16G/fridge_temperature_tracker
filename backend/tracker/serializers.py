from rest_framework import serializers
from .models import Device, Reading, TemperatureAlert

class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = '__all__'

class ReadingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reading
        fields = '__all__'

class TemperatureAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemperatureAlert
        fields = '__all__'