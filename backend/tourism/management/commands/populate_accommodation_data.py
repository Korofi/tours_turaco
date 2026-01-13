from django.core.management.base import BaseCommand
from tourism.models import Accommodation, AccommodationType, Destination, Category


class Command(BaseCommand):
    help = 'Populate sample accommodation data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample accommodations...')
        
        # Get or create accommodation types
        hotel_type, _ = AccommodationType.objects.get_or_create(
            name="Hotel",
            defaults={'description': 'Traditional hotel accommodation'}
        )
        
        apartment_type, _ = AccommodationType.objects.get_or_create(
            name="Apartment", 
            defaults={'description': 'Self-contained apartment'}
        )
        
        # Use existing destinations or create simple ones if none exist
        destinations = list(Destination.objects.all()[:2])
        if len(destinations) < 2:
            # Create a category first if needed
            category, _ = Category.objects.get_or_create(
                name="City",
                defaults={'description': 'Urban destinations'}
            )
            
            # Create destinations with required fields
            dest1, _ = Destination.objects.get_or_create(
                name="Paris",
                defaults={
                    'category': category,
                    'short_description': 'City of Light',
                    'description': 'Beautiful capital of France',
                    'country': 'France',
                    'city': 'Paris',
                    'price': 200.00,  # Required field
                    'is_active': True
                }
            )
            destinations.append(dest1)
        
        # Sample accommodations data
        accommodations_data = [
            {
                'name': 'Luxury City Hotel',
                'accommodation_type': hotel_type,
                'destination': destinations[0],
                'description': 'A luxury hotel in the heart of the city with stunning views.',
                'short_description': 'Luxury hotel with city views',
                'host_name': 'Hotel Management',
                'address': '123 Main Street',
                'bedrooms': 1,
                'bathrooms': 1.0,
                'max_guests': 2,
                'price_per_night': 250.00,
                'rating': 4.8,
                'review_count': 127,
                'featured': True,
                'is_active': True
            },
            {
                'name': 'Cozy Downtown Apartment',
                'accommodation_type': apartment_type,
                'destination': destinations[0] if len(destinations) == 1 else destinations[1],
                'description': 'A cozy apartment in the downtown area with modern amenities.',
                'short_description': 'Modern downtown apartment',
                'host_name': 'Sarah Johnson',
                'address': '45 Downtown Ave',
                'bedrooms': 2,
                'bathrooms': 1.5,
                'max_guests': 4,
                'price_per_night': 180.00,
                'rating': 4.6,
                'review_count': 89,
                'featured': True,
                'is_active': True
            },
            {
                'name': 'City Center Studio',
                'accommodation_type': apartment_type,
                'destination': destinations[0],
                'description': 'A modern studio apartment in the center of the city.',
                'short_description': 'Central city studio',
                'host_name': 'John Doe',
                'address': '78 Center Street',
                'bedrooms': 1,
                'bathrooms': 1.0,
                'max_guests': 2,
                'price_per_night': 120.00,
                'rating': 4.4,
                'review_count': 56,
                'featured': True,
                'is_active': True
            }
        ]

        created_count = 0
        for acc_data in accommodations_data:
            acc, created = Accommodation.objects.get_or_create(
                name=acc_data['name'],
                defaults=acc_data
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created_count} accommodations'))
        self.stdout.write(self.style.SUCCESS('Accommodation data population completed!'))
