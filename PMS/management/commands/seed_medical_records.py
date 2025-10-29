import random
from django.core.management.base import BaseCommand
from PMS.models import MedicalRecord, Patient, Staff, Appointment  # Replace 'your_app' with your app name

class Command(BaseCommand):
    help = 'Seed the database with MedicalRecord entries'

    def add_arguments(self, parser):
        parser.add_argument(
            '--number',
            type=int,
            default=5,
            help='Number of medical records to create per patient',
        )

    def handle(self, *args, **options):
        number = options['number']

        patients = Patient.objects.all()
        doctors = Staff.objects.filter(attr_role__attr_role_code='DOCTOR')
        appointments = Appointment.objects.all()

        if not patients.exists():
            self.stdout.write(self.style.WARNING('No patients found. Add some patients first.'))
            return
        if not doctors.exists():
            self.stdout.write(self.style.WARNING('No doctors found. Add some doctors first.'))
            return

        severities = ['MILD', 'MODERATE', 'SEVERE', 'CRITICAL']

        for patient in patients:
            for _ in range(number):
                doctor = random.choice(doctors)
                appointment = random.choice(appointments) if appointments.exists() else None

                height = round(random.uniform(150, 200), 1)  # cm
                weight = round(random.uniform(50, 120), 1)   # kg

                record = MedicalRecord(
                    attr_patient=patient,
                    attr_doctor=doctor,
                    attr_appointment=appointment,
                    attr_temperature=round(random.uniform(36.0, 39.0), 1),
                    attr_blood_pressure_systolic=random.randint(100, 160),
                    attr_blood_pressure_diastolic=random.randint(60, 100),
                    attr_heart_rate=random.randint(60, 120),
                    attr_respiratory_rate=random.randint(12, 25),
                    attr_oxygen_saturation=round(random.uniform(90, 100), 1),
                    attr_height=height,
                    attr_weight=weight,
                    attr_subjective="Patient complains of general discomfort.",
                    attr_objective="Vitals and examination noted.",
                    attr_assessment="Preliminary assessment done.",
                    attr_plan="Follow-up in one week.",
                    attr_symptoms="Headache, fatigue",
                    attr_diagnosis="General malaise",
                    attr_icd_code="R53.0",
                    attr_severity=random.choice(severities)
                )
                record.save()
                self.stdout.write(self.style.SUCCESS(
                    f"Created medical record {record.attr_record_id} for patient {patient}"
                ))

        self.stdout.write(self.style.SUCCESS('Seeding MedicalRecords completed successfully.'))
