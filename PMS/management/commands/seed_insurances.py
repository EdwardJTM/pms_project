import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from PMS.models import Insurance, Patient  # Replace 'your_app' with your app name

class Command(BaseCommand):
    help = 'Seed the database with Insurance records'

    def add_arguments(self, parser):
        parser.add_argument(
            '--number',
            type=int,
            default=10,
            help='Number of insurance records to create per patient',
        )

    def handle(self, *args, **options):
        number = options['number']
        insurance_providers = ['Blue Cross', 'Aetna', 'United Healthcare', 'Cigna', 'Humana']
        coverage_types = ['HMO', 'PPO', 'EPO', 'POS']
        
        patients = Patient.objects.all()
        if not patients.exists():
            self.stdout.write(self.style.WARNING('No patients found. Add some patients first.'))
            return

        for patient in patients:
            for _ in range(number):
                effective_date = date.today() - timedelta(days=random.randint(0, 365*5))
                expiration_date = effective_date + timedelta(days=random.randint(365, 365*5))

                insurance = Insurance(
                    attr_patient=patient,
                    attr_insurance_provider=random.choice(insurance_providers),
                    attr_insurance_plan_name=f"{random.choice(['Basic', 'Premium', 'Gold', 'Platinum'])} Plan",
                    attr_insurance_id_number=f"ID{random.randint(100000,999999)}",
                    attr_group_number=f"GRP{random.randint(1000,9999)}",
                    attr_coverage_type=random.choice(coverage_types),
                    attr_is_primary=random.choice([True, False]),
                    attr_effective_date=effective_date,
                    attr_expiration_date=expiration_date,
                    attr_provider_phone=f"+1{random.randint(2000000000, 9999999999)}",
                    attr_provider_address=f"{random.randint(100,999)} Example Street, City, Country"
                )
                insurance.save()
                self.stdout.write(self.style.SUCCESS(f"Created insurance {insurance.attr_insurance_id} for patient {patient}"))

        self.stdout.write(self.style.SUCCESS('Seeding completed successfully.'))
