# your_app/management/commands/seed_patients.py
from django.core.management.base import BaseCommand
from PMS.models import Patient, Gender
from django.contrib.auth.models import User
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = 'Seed the database with test patient data'

    def handle(self, *args, **options):
        # Get or create a gender
        gender, created = Gender.objects.get_or_create(
            attr_gender_name='Male',
            defaults={
                'attr_gender_code': 'M',
                'attr_description': 'Male gender'
            }
        )

        test_patients = [
            {
                'attr_first_name': 'John',
                'attr_last_name': 'Doe',
                'attr_date_of_birth': date(1985, 5, 15),
                'attr_gender': gender,
                'attr_email': 'john.doe@example.com',
                'attr_phone_primary': '+263771234567',
                'attr_address_line1': '123 Main Street',
                'attr_city': 'Harare',
                'attr_emergency_contact_name': 'Jane Doe',
                'attr_emergency_contact_phone': '+263772345678',
                'attr_emergency_contact_relationship': 'Wife'
            },
            {
                'attr_first_name': 'Sarah',
                'attr_last_name': 'Majoni',
                'attr_date_of_birth': date(1990, 8, 22),
                'attr_gender': gender,
                'attr_email': 'sarah.smith@example.com',
                'attr_phone_primary': '+263773456789',
                'attr_address_line1': '456 Oak Avenue',
                'attr_city': 'Bulawayo',
                'attr_emergency_contact_name': 'Mike Smith',
                'attr_emergency_contact_phone': '+263774567890',
                'attr_emergency_contact_relationship': 'Husband'
            },
            {
                'attr_first_name': 'David',
                'attr_last_name': 'Johnson',
                'attr_date_of_birth': date(1978, 3, 10),
                'attr_gender': gender,
                'attr_email': 'david.johnson@example.com',
                'attr_phone_primary': '+263775678901',
                'attr_address_line1': '789 Pine Road',
                'attr_city': 'Mutare',
                'attr_emergency_contact_name': 'Lisa Johnson',
                'attr_emergency_contact_phone': '+263776789012',
                'attr_emergency_contact_relationship': 'Sister'
            }
        ]

        patients_created = 0
        
        for patient_data in test_patients:
            # Check if patient already exists by email
            if not Patient.objects.filter(attr_email=patient_data['attr_email']).exists():
                patient = Patient(**patient_data)
                patient.save()
                patients_created += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created patient: {patient.attr_first_name} {patient.attr_last_name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {patients_created} test patients')
        )