import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from PMS.models import Prescription, Patient, Staff, MedicalRecord, MedicationRoute  # Replace 'your_app'

class Command(BaseCommand):
    help = 'Seed Prescription records'

    def add_arguments(self, parser):
        parser.add_argument('--number', type=int, default=5, help='Number of prescriptions per patient')

    def handle(self, *args, **options):
        number = options['number']

        patients = Patient.objects.all()
        doctors = Staff.objects.filter(attr_role__attr_role_code='DOCTOR')
        medical_records = MedicalRecord.objects.all()
        routes = MedicationRoute.objects.all()

        if not patients.exists() or not doctors.exists() or not routes.exists():
            self.stdout.write(self.style.WARNING('Ensure patients, doctors, and medication routes exist.'))
            return

        statuses = ['ACTIVE', 'COMPLETED', 'CANCELLED', 'EXPIRED']

        for patient in patients:
            for _ in range(number):
                doctor = random.choice(doctors)
                medical_record = random.choice(medical_records) if medical_records.exists() else None
                route = random.choice(routes)

                start_date = date.today() - timedelta(days=random.randint(0, 30))
                duration_days = random.choice([5,7,10,14])
                end_date = start_date + timedelta(days=duration_days)

                prescription = Prescription(
                    attr_patient=patient,
                    attr_doctor=doctor,
                    attr_medical_record=medical_record,
                    attr_medication_name=random.choice(['Paracetamol', 'Ibuprofen', 'Amoxicillin', 'Metformin']),
                    attr_dosage=random.choice(['500mg', '250mg', '1g']),
                    attr_frequency=random.choice(['Once a day', 'Twice a day', 'Three times a day']),
                    attr_route=route,
                    attr_duration=f"{duration_days} days",
                    attr_quantity=str(duration_days * random.randint(1,3)),
                    attr_refills=random.randint(0,2),
                    attr_instructions="Take after meals",
                    attr_start_date=start_date,
                    attr_end_date=end_date,
                    attr_status=random.choice(statuses)
                )
                prescription.save()
                self.stdout.write(self.style.SUCCESS(f"Created prescription {prescription.attr_prescription_id} for patient {patient}"))

        self.stdout.write(self.style.SUCCESS('Seeding Prescription completed successfully.'))
