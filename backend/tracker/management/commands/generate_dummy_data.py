from django.core.management.base import BaseCommand
from tracker.models import Device, Reading
from django.utils import timezone
import random
from datetime import timedelta

class Command(BaseCommand):
    help = 'Generates dummy data for the fridge tracker'

    def handle(self, *args, **kwargs):
        self.stdout.write('Generating dummy data...')

        # clear existing data
        Device.objects.all().delete()
        
        # Create Devices
        fridge = Device.objects.create(name="Main Kitchen Fridge", device_type="fridge", location="Kitchen")
        freezer = Device.objects.create(name="Walk-in Freezer", device_type="freezer", location="Storage Room")
        
        self.stdout.write(f'Created devices: {fridge}, {freezer}')

        # Generate Readings for the last 24 hours (one every 15 mins)
        now = timezone.now()
        readings_to_create = []

        # Fridge logic: fluctuate around 4°C, slight spike at noon
        # Freezer logic: fluctuate around -18°C
        
        for i in range(24 * 4): # 96 readings
            time_offset = timedelta(minutes=15 * i)
            timestamp = now - time_offset
            
            # Fridge Temp
            base_temp_f = 4.0
            if 11 <= timestamp.hour <= 13: # Lunch rush
                base_temp_f += 2.0
            noise_f = random.uniform(-1.0, 1.5)
            temp_f = base_temp_f + noise_f
            
            readings_to_create.append(Reading(
                device=fridge,
                temperature=round(temp_f, 2),
                humidity=random.uniform(40, 60),
                timestamp=timestamp
            ))

            # Freezer Temp
            base_temp_z = -18.0
            noise_z = random.uniform(-0.5, 0.5)
            temp_z = base_temp_z + noise_z

            readings_to_create.append(Reading(
                device=freezer,
                temperature=round(temp_z, 2),
                humidity=random.uniform(10, 20),
                timestamp=timestamp
            ))

        Reading.objects.bulk_create(readings_to_create)
        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(readings_to_create)} readings.'))
