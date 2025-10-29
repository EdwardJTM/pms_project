from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from PMS.models import Staff, StaffRole, Department
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed staff members data'

    def handle(self, *args, **options):
        staff_data = [
            # username, first_name, last_name, email, role_code, department_code, specialization, license, phone, office, schedule
            ('sarah.johnson', 'Sarah', 'Johnson', 'sarah.johnson@stannes.com', 'DOCTOR', 'ER', 'Cardiology', 'MED123456', '+263771234567', 'Cardiology Wing, Room 101', {'monday': {'start': '08:00', 'end': '17:00'}, 'tuesday': {'start': '08:00', 'end': '17:00'}, 'wednesday': {'start': '08:00', 'end': '17:00'}, 'thursday': {'start': '08:00', 'end': '17:00'}, 'friday': {'start': '08:00', 'end': '16:00'}}),
            # ... add all staff members
        ]

        for data in staff_data:
            username, first_name, last_name, email, role_code, dept_code, specialization, license, phone, office, schedule = data
            
            # Create or get user
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'first_name': first_name,
                    'last_name': last_name,
                    'email': email,
                    'is_staff': True,
                    'is_active': True
                }
            )
            if created:
                user.set_password('TempPass123!')  # Set a temporary password
                user.save()

            # Get role and department
            role = StaffRole.objects.get(attr_role_code=role_code)
            department = Department.objects.get(attr_department_code=dept_code)

            # Create staff
            Staff.objects.create(
                attr_user=user,
                attr_first_name=first_name,
                attr_last_name=last_name,
                attr_role=role,
                attr_department=department,
                attr_email=email,
                attr_phone=phone,
                attr_specialization=specialization,
                attr_license_number=license,
                attr_office_location=office,
                attr_work_schedule=schedule
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded staff data'))