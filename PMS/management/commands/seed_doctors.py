# your_app/management/commands/seed_doctors.py
from django.core.management.base import BaseCommand
from PMS.models import Staff, StaffRole, Department, User
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Seed the database with test doctor data'

    def handle(self, *args, **options):
        # Create or get staff role
        doctor_role, created = StaffRole.objects.get_or_create(
            attr_role_code='DOCTOR',
            defaults={
                'attr_role_name': 'Doctor',
                'attr_description': 'Medical Doctor'
            }
        )

        # Create or get department
        emergency_dept, created = Department.objects.get_or_create(
            attr_department_code='ER',
            defaults={
                'attr_department_name': 'Emergency Department',
                'attr_description': 'Emergency and Critical Care'
            }
        )

        test_doctors = [
            {
                'attr_first_name': 'James',
                'attr_last_name': 'Wilson',
                'attr_email': 'dr.james.wilson@stannes.gov.zw',  # Replace with actual email
                'attr_phone': '+263771122334',
                'attr_specialization': 'Emergency Medicine',
                'attr_license_number': 'MED12345',
                'attr_role': doctor_role,
                'attr_department': emergency_dept,
            },
            {
                'attr_first_name': 'Sarah',
                'attr_last_name': 'Johnson',
                'attr_email': 'dr.sarah.johnson@stannes.gov.zw',  # Replace with actual email
                'attr_phone': '+263772233445',
                'attr_specialization': 'Internal Medicine',
                'attr_license_number': 'MED12346',
                'attr_role': doctor_role,
                'attr_department': emergency_dept,
            }
        ]

        doctors_created = 0
        
        for doctor_data in test_doctors:
            # Check if doctor already exists by email
            if not Staff.objects.filter(attr_email=doctor_data['attr_email']).exists():
                # Create user account
                username = doctor_data['attr_email'].split('@')[0]
                user = User.objects.create_user(
                    username=username,
                    email=doctor_data['attr_email'],
                    password='temp123!'  # Change this in production
                )
                
                # Create staff record
                doctor = Staff(
                    attr_user=user,
                    **doctor_data
                )
                doctor.save()
                doctors_created += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created doctor: Dr. {doctor.attr_first_name} {doctor.attr_last_name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {doctors_created} test doctors')
        )