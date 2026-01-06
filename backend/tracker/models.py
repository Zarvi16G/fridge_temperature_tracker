from django.db import models

class Device(models.Model):
    DEVICE_TYPES = [
        ('fridge', 'Fridge'),
        ('freezer', 'Freezer'),
    ]
    name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPES)
    location = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_device_type_display()})"

class Reading(models.Model):
    device = models.ForeignKey(Device, related_name='readings', on_delete=models.CASCADE)
    temperature = models.FloatField()
    humidity = models.FloatField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.device.name} - {self.temperature}°C at {self.timestamp}"

class TemperatureAlert(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    temperature = models.FloatField()
    alert_message = models.CharField(max_length=255)

    def __str__(self):
        return f"Alert for {self.device.name if self.device else 'Unknown'}: {self.alert_message}"