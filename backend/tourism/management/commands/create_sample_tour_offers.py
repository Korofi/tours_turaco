from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from tourism.models import TourOffer, Tour, TourDestination
import random


class Command(BaseCommand):
    help = 'Create sample TourOffer data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample TourOffer data...')

        # Clear existing offers
        TourOffer.objects.all().delete()

        # Get some existing tours and destinations (if any)
        tours = list(Tour.objects.all()[:5])
        destinations = list(TourDestination.objects.all()[:5])

        sample_offers = [
            {
                'title': 'Early Bird Special',
                'subtitle': 'Book Now & Save',
                'main_title': 'Amazing Summer Adventure',
                'description': 'Join us for an incredible summer adventure with breathtaking views, exciting activities, and unforgettable memories. This limited-time offer includes accommodation, meals, and guided tours.',
                'price': 299.00,
                'original_price': 399.00,
                'discount_percentage': 25,
                'offer_expires_at': timezone.now() + timedelta(days=30),
                'button_text': 'Book Now',
                'button_link': '/booking',
                'featured': True,
                'is_active': True,
                'order': 1
            },
            {
                'title': 'Weekend Getaway',
                'subtitle': 'Perfect for Couples',
                'main_title': 'Romantic Mountain Retreat',
                'description': 'Escape to the mountains for a romantic weekend getaway. Enjoy cozy accommodations, candlelight dinners, and scenic hiking trails. Perfect for couples looking to reconnect.',
                'price': 199.00,
                'original_price': 249.00,
                'discount_percentage': 20,
                'offer_expires_at': timezone.now() + timedelta(days=15),
                'button_text': 'Reserve Now',
                'button_link': '/booking',
                'featured': True,
                'is_active': True,
                'order': 2
            },
            {
                'title': 'Family Fun Package',
                'subtitle': 'Kids Under 12 Free',
                'main_title': 'Beach Resort Adventure',
                'description': 'Bring the whole family for an amazing beach vacation! Kids under 12 stay and eat free. Includes water sports, kids club activities, and evening entertainment.',
                'price': 449.00,
                'original_price': 599.00,
                'discount_percentage': 25,
                'offer_expires_at': timezone.now() + timedelta(days=45),
                'button_text': 'Book Family Trip',
                'button_link': '/booking',
                'featured': True,
                'is_active': True,
                'order': 3
            },
            {
                'title': 'Last Minute Deal',
                'subtitle': 'Save 40%',
                'main_title': 'City Explorer Package',
                'description': 'Discover the city like never before with our comprehensive explorer package. Includes guided tours, museum passes, local transportation, and insider dining recommendations.',
                'price': 179.00,
                'original_price': 299.00,
                'discount_percentage': 40,
                'offer_expires_at': timezone.now() + timedelta(days=7),
                'button_text': 'Grab Deal',
                'button_link': '/booking',
                'featured': False,
                'is_active': True,
                'order': 4
            },
            {
                'title': 'Adventure Seeker',
                'subtitle': 'Thrill & Excitement',
                'main_title': 'Extreme Sports Package',
                'description': 'For the adrenaline junkies! Experience bungee jumping, rock climbing, white water rafting, and zip-lining. All safety equipment and professional instruction included.',
                'price': 349.00,
                'original_price': 449.00,
                'discount_percentage': 22,
                'offer_expires_at': timezone.now() + timedelta(days=60),
                'button_text': 'Join Adventure',
                'button_link': '/booking',
                'featured': False,
                'is_active': True,
                'order': 5
            },
            {
                'title': 'Cultural Journey',
                'subtitle': 'Immersive Experience',
                'main_title': 'Historic Heritage Tour',
                'description': 'Immerse yourself in local culture and history. Visit ancient sites, traditional markets, local artisans, and enjoy authentic regional cuisine with expert local guides.',
                'price': 259.00,
                'original_price': 329.00,
                'discount_percentage': 21,
                'offer_expires_at': timezone.now() + timedelta(days=25),
                'button_text': 'Explore Culture',
                'button_link': '/booking',
                'featured': False,
                'is_active': True,
                'order': 6
            }
        ]

        created_count = 0
        for i, offer_data in enumerate(sample_offers):
            # Randomly assign a tour and destination if available
            if tours and random.choice([True, False]):
                offer_data['related_tour'] = random.choice(tours)
            
            if destinations and random.choice([True, False]):
                offer_data['related_destination'] = random.choice(destinations)

            try:
                offer = TourOffer.objects.create(**offer_data)
                created_count += 1
                self.stdout.write(f'Created offer: {offer.title}')
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Failed to create offer {offer_data["title"]}: {e}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} tour offers!')
        )
