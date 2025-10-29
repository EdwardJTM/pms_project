# your_app/management/commands/seed_beds.py
from django.core.management.base import BaseCommand
from django.utils import timezone
from PMS.models import Bed


class Command(BaseCommand):
    help = 'Seed the database with initial bed data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear all existing beds before seeding',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Clearing all existing beds...')
            Bed.objects.all().delete()
            self.stdout.write(
                self.style.SUCCESS('Successfully cleared all beds')
            )

        initial_beds = [
            # General Ward Beds
            {
                'attr_bed_number': 'B-101',
                'attr_room_number': 'Room 101',
                'attr_ward': 'General Ward',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True}
            },
            {
                'attr_bed_number': 'B-102',
                'attr_room_number': 'Room 102',
                'attr_ward': 'General Ward',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True}
            },
            {
                'attr_bed_number': 'B-103',
                'attr_room_number': 'Room 103',
                'attr_ward': 'General Ward',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True}
            },
            {
                'attr_bed_number': 'B-104',
                'attr_room_number': 'Room 104',
                'attr_ward': 'General Ward',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True}
            },
            
            # Private Room Beds
            {
                'attr_bed_number': 'P-201',
                'attr_room_number': 'Room 201',
                'attr_ward': 'Private Rooms',
                'attr_bed_type': 'PRIVATE',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'tv': True, 'private_bathroom': True}
            },
            {
                'attr_bed_number': 'P-202',
                'attr_room_number': 'Room 202',
                'attr_ward': 'Private Rooms',
                'attr_bed_type': 'PRIVATE',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'tv': True, 'private_bathroom': True}
            },
            {
                'attr_bed_number': 'P-203',
                'attr_room_number': 'Room 203',
                'attr_ward': 'Private Rooms',
                'attr_bed_type': 'PRIVATE',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'tv': True, 'private_bathroom': True}
            },
            
            # ICU Beds
            {
                'attr_bed_number': 'ICU-01',
                'attr_room_number': 'ICU Room 1',
                'attr_ward': 'ICU',
                'attr_bed_type': 'ICU',
                'attr_features': {'oxygen': True, 'monitor': True, 'ventilator': True, 'defibrillator': True, 'iv_pump': True}
            },
            {
                'attr_bed_number': 'ICU-02',
                'attr_room_number': 'ICU Room 2',
                'attr_ward': 'ICU',
                'attr_bed_type': 'ICU',
                'attr_features': {'oxygen': True, 'monitor': True, 'ventilator': True, 'defibrillator': True, 'iv_pump': True}
            },
            
            # Emergency Department Beds
            {
                'attr_bed_number': 'ER-01',
                'attr_room_number': 'Emergency Bay 1',
                'attr_ward': 'Emergency',
                'attr_bed_type': 'EMERGENCY',
                'attr_features': {'oxygen': True, 'monitor': True, 'defibrillator': True, 'trauma_kit': True}
            },
            {
                'attr_bed_number': 'ER-02',
                'attr_room_number': 'Emergency Bay 2',
                'attr_ward': 'Emergency',
                'attr_bed_type': 'EMERGENCY',
                'attr_features': {'oxygen': True, 'monitor': True, 'defibrillator': True, 'trauma_kit': True}
            },
            {
                'attr_bed_number': 'ER-03',
                'attr_room_number': 'Emergency Bay 3',
                'attr_ward': 'Emergency',
                'attr_bed_type': 'EMERGENCY',
                'attr_features': {'oxygen': True, 'monitor': True, 'defibrillator': True, 'trauma_kit': True}
            },
            
            # Maternity Ward Beds
            {
                'attr_bed_number': 'M-301',
                'attr_room_number': 'Maternity Room 1',
                'attr_ward': 'Maternity',
                'attr_bed_type': 'PRIVATE',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'baby_bassinet': True, 'private_bathroom': True}
            },
            {
                'attr_bed_number': 'M-302',
                'attr_room_number': 'Maternity Room 2',
                'attr_ward': 'Maternity',
                'attr_bed_type': 'PRIVATE',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'baby_bassinet': True, 'private_bathroom': True}
            },
            
            # Pediatrics Ward Beds
            {
                'attr_bed_number': 'PED-401',
                'attr_room_number': 'Pediatrics Room 1',
                'attr_ward': 'Pediatrics',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'child_friendly': True}
            },
            {
                'attr_bed_number': 'PED-402',
                'attr_room_number': 'Pediatrics Room 2',
                'attr_ward': 'Pediatrics',
                'attr_bed_type': 'GENERAL',
                'attr_features': {'oxygen': True, 'monitor': True, 'call_bell': True, 'child_friendly': True}
            }
        ]

        beds_created = 0
        beds_updated = 0

        for bed_data in initial_beds:
            bed_number = bed_data['attr_bed_number']
            
            # Check if bed already exists
            bed, created = Bed.objects.get_or_create(
                attr_bed_number=bed_number,
                defaults=bed_data
            )
            
            if created:
                beds_created += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created bed: {bed_number}')
                )
            else:
                # Update existing bed with new data
                for key, value in bed_data.items():
                    setattr(bed, key, value)
                bed.save()
                beds_updated += 1
                self.stdout.write(
                    self.style.WARNING(f'Updated bed: {bed_number}')
                )

        total_beds = beds_created + beds_updated
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully seeded {total_beds} beds '
                f'({beds_created} created, {beds_updated} updated)'
            )
        )

        # Display bed statistics by ward
        self.stdout.write('\nBed Statistics by Ward:')
        self.stdout.write('-' * 30)
        
        from django.db.models import Count
        ward_stats = Bed.objects.values('attr_ward').annotate(
            total=Count('attr_bed_id'),
            available=Count('attr_bed_id', filter=models.Q(attr_is_occupied=False)),
            occupied=Count('attr_bed_id', filter=models.Q(attr_is_occupied=True))
        ).order_by('attr_ward')
        
        for stat in ward_stats:
            self.stdout.write(
                f"{stat['attr_ward']}: {stat['total']} total "
                f"({stat['available']} available, {stat['occupied']} occupied)"
            )