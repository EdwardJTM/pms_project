import random
from django.core.management.base import BaseCommand
from PMS.models import AppointmentType  # Replace 'your_app' with your app name

class Command(BaseCommand):
    help = 'Seed the database with AppointmentType records'

    def add_arguments(self, parser):
        parser.add_argument(
            '--number',
            type=int,
            default=5,
            help='Number of appointment types to create',
        )

    def handle(self, *args, **options):
        number = options['number']

        # Sample names and colors
        type_names = [
            'Consultation', 'Follow-up', 'Emergency', 'Routine Checkup',
            'Vaccination', 'Therapy Session', 'Surgery Consultation'
        ]
        colors = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6']

        for i in range(number):
            name = random.choice(type_names)
            type_code = name.upper().replace(" ", "_")

            # Ensure uniqueness of type_code
            if AppointmentType.objects.filter(attr_type_code=type_code).exists():
                type_code += f"_{random.randint(100,999)}"

            appointment_type = AppointmentType(
                attr_type_name=name,
                attr_type_code=type_code,
                attr_default_duration=random.choice([15, 30, 45, 60]),
                attr_description=f"This is a {name.lower()} appointment type.",
                attr_color=random.choice(colors),
                attr_is_active=True
            )
            appointment_type.save()
            self.stdout.write(self.style.SUCCESS(f"Created appointment type {appointment_type.attr_appointment_type_id} - {name}"))

        self.stdout.write(self.style.SUCCESS('Seeding AppointmentType completed successfully.'))
