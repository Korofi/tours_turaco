from django.core.management.base import BaseCommand
from tourism.models import ServiceType, AccommodationType, Amenity


class Command(BaseCommand):
    help = 'Populate Airbnb-related data (service types, accommodation types, amenities)'

    def handle(self, *args, **options):
        # Add Airbnb as a service type
        airbnb_service, created = ServiceType.objects.get_or_create(
            name='AirBnB',
            defaults={
                'icon_class': 'fa-home',
                'description': 'Private accommodations and vacation rentals',
                'order': 5,
                'is_active': True
            }
        )
        if created:
            self.stdout.write(
                self.style.SUCCESS(f'Created service type: {airbnb_service.name}')
            )
        else:
            self.stdout.write(f'Service type already exists: {airbnb_service.name}')

        # Create accommodation types
        accommodation_types = [
            {
                'name': 'Apartment',
                'description': 'Complete apartment with private entrance',
                'icon_class': 'fa-building',
                'order': 1
            },
            {
                'name': 'House',
                'description': 'Entire house for your exclusive use',
                'icon_class': 'fa-home',
                'order': 2
            },
            {
                'name': 'Villa',
                'description': 'Luxury villa with premium amenities',
                'icon_class': 'fa-house-chimney',
                'order': 3
            },
            {
                'name': 'Studio',
                'description': 'Compact studio apartment',
                'icon_class': 'fa-bed',
                'order': 4
            },
            {
                'name': 'Condo',
                'description': 'Condominium unit',
                'icon_class': 'fa-building-user',
                'order': 5
            },
            {
                'name': 'Cottage',
                'description': 'Cozy cottage retreat',
                'icon_class': 'fa-house-tree',
                'order': 6
            },
            {
                'name': 'Loft',
                'description': 'Stylish loft space',
                'icon_class': 'fa-warehouse',
                'order': 7
            },
            {
                'name': 'Penthouse',
                'description': 'Luxury penthouse with views',
                'icon_class': 'fa-building-flag',
                'order': 8
            }
        ]

        for acc_type_data in accommodation_types:
            acc_type, created = AccommodationType.objects.get_or_create(
                name=acc_type_data['name'],
                defaults=acc_type_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created accommodation type: {acc_type.name}')
                )
            else:
                self.stdout.write(f'Accommodation type already exists: {acc_type.name}')

        # Create amenities
        amenities = [
            # Basic amenities
            {'name': 'WiFi', 'icon_class': 'fa-wifi', 'category': 'basic', 'order': 1},
            {'name': 'Air Conditioning', 'icon_class': 'fa-snowflake', 'category': 'basic', 'order': 2},
            {'name': 'Heating', 'icon_class': 'fa-fire', 'category': 'basic', 'order': 3},
            {'name': 'TV', 'icon_class': 'fa-tv', 'category': 'basic', 'order': 4},
            {'name': 'Parking', 'icon_class': 'fa-car', 'category': 'basic', 'order': 5},
            
            # Kitchen amenities
            {'name': 'Kitchen', 'icon_class': 'fa-utensils', 'category': 'kitchen', 'order': 1},
            {'name': 'Refrigerator', 'icon_class': 'fa-snowflake', 'category': 'kitchen', 'order': 2},
            {'name': 'Microwave', 'icon_class': 'fa-microwave', 'category': 'kitchen', 'order': 3},
            {'name': 'Dishwasher', 'icon_class': 'fa-sink', 'category': 'kitchen', 'order': 4},
            {'name': 'Coffee Maker', 'icon_class': 'fa-mug-hot', 'category': 'kitchen', 'order': 5},
            
            # Bathroom amenities
            {'name': 'Hair Dryer', 'icon_class': 'fa-wind', 'category': 'bathroom', 'order': 1},
            {'name': 'Shampoo', 'icon_class': 'fa-bottle-droplet', 'category': 'bathroom', 'order': 2},
            {'name': 'Hot Water', 'icon_class': 'fa-droplet', 'category': 'bathroom', 'order': 3},
            {'name': 'Towels', 'icon_class': 'fa-bath', 'category': 'bathroom', 'order': 4},
            
            # Entertainment
            {'name': 'Netflix', 'icon_class': 'fa-play', 'category': 'entertainment', 'order': 1},
            {'name': 'Sound System', 'icon_class': 'fa-speaker', 'category': 'entertainment', 'order': 2},
            {'name': 'Board Games', 'icon_class': 'fa-chess', 'category': 'entertainment', 'order': 3},
            {'name': 'Books', 'icon_class': 'fa-book', 'category': 'entertainment', 'order': 4},
            
            # Outdoor amenities
            {'name': 'Pool', 'icon_class': 'fa-swimmer', 'category': 'outdoor', 'order': 1},
            {'name': 'Gym', 'icon_class': 'fa-dumbbell', 'category': 'outdoor', 'order': 2},
            {'name': 'Garden', 'icon_class': 'fa-tree', 'category': 'outdoor', 'order': 3},
            {'name': 'Balcony', 'icon_class': 'fa-building-columns', 'category': 'outdoor', 'order': 4},
            {'name': 'BBQ Grill', 'icon_class': 'fa-fire-burner', 'category': 'outdoor', 'order': 5},
            
            # Safety amenities
            {'name': 'Smoke Detector', 'icon_class': 'fa-smoke', 'category': 'safety', 'order': 1},
            {'name': 'Carbon Monoxide Detector', 'icon_class': 'fa-shield-exclamation', 'category': 'safety', 'order': 2},
            {'name': 'First Aid Kit', 'icon_class': 'fa-kit-medical', 'category': 'safety', 'order': 3},
            {'name': 'Fire Extinguisher', 'icon_class': 'fa-fire-extinguisher', 'category': 'safety', 'order': 4},
            
            # Accessibility
            {'name': 'Wheelchair Accessible', 'icon_class': 'fa-wheelchair', 'category': 'accessibility', 'order': 1},
            {'name': 'Step-free Access', 'icon_class': 'fa-door-open', 'category': 'accessibility', 'order': 2},
            
            # Other
            {'name': 'Washer', 'icon_class': 'fa-washing-machine', 'category': 'other', 'order': 1},
            {'name': 'Dryer', 'icon_class': 'fa-dryer', 'category': 'other', 'order': 2},
            {'name': 'Iron', 'icon_class': 'fa-iron', 'category': 'other', 'order': 3},
            {'name': 'Pets Allowed', 'icon_class': 'fa-paw', 'category': 'other', 'order': 4},
            {'name': 'Smoking Allowed', 'icon_class': 'fa-smoking', 'category': 'other', 'order': 5},
        ]

        for amenity_data in amenities:
            amenity, created = Amenity.objects.get_or_create(
                name=amenity_data['name'],
                defaults=amenity_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created amenity: {amenity.name}')
                )
            else:
                self.stdout.write(f'Amenity already exists: {amenity.name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully populated Airbnb data!')
        )
