#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from tourism.models import AirTicketTour, AirTicketDestination

# First, let's check if we have any destinations
dest_count = AirTicketDestination.objects.count()
print(f"Available destinations: {dest_count}")

# Create sample tour packages for the three tabs
tour_packages = [
    # Tour Package Tab
    {
        'name': 'Greece Tour Package',
        'tour_type': 'vacation',
        'description': 'Explore the ancient beauty of Greece with visits to Athens, Santorini, and Mykonos. Experience rich history, stunning islands, and delicious Mediterranean cuisine.',
        'short_description': 'Ancient history meets island paradise in this comprehensive Greece adventure.',
        'price': 980.00,
        'duration_days': 7,
        'max_passengers': 15,
        'includes': 'Flight tickets\nHotel accommodations\nBreakfast daily\nGuided tours\nTransportation',
        'excludes': 'Lunch and dinner\nPersonal expenses\nOptional activities',
        'featured': True,
        'is_active': True
    },
    {
        'name': 'Italy Tour Package',
        'tour_type': 'vacation',
        'description': 'Discover the romance of Italy from Rome to Venice. Visit iconic landmarks, enjoy world-class cuisine, and immerse yourself in Renaissance art and culture.',
        'short_description': 'From Roman ruins to Venetian canals - the best of Italy awaits.',
        'price': 1180.00,
        'duration_days': 8,
        'max_passengers': 12,
        'includes': 'Round-trip flights\n4-star hotels\nDaily breakfast\nMuseum tickets\nTrain between cities',
        'excludes': 'Meals (except breakfast)\nPersonal shopping\nTips for guides',
        'featured': True,
        'is_active': True
    },
    {
        'name': 'Dubai Tour Package',
        'tour_type': 'vacation',
        'description': 'Experience the luxury and wonder of Dubai with visits to Burj Khalifa, Dubai Mall, desert safaris, and pristine beaches.',
        'short_description': 'Modern luxury meets traditional culture in the heart of the UAE.',
        'price': 1299.00,
        'duration_days': 5,
        'max_passengers': 20,
        'includes': 'Flights\nLuxury hotel stay\nDesert safari\nCity tour\nShopping mall visits',
        'excludes': 'Visa fees\nOptional activities\nPersonal expenses',
        'featured': True,
        'is_active': True
    },
    {
        'name': 'Paris Tour Package',
        'tour_type': 'vacation',
        'description': 'Fall in love with Paris - the City of Light. Visit the Eiffel Tower, Louvre Museum, and stroll along the Seine River.',
        'short_description': 'Romance, art, and cuisine combine in the world\'s most beautiful city.',
        'price': 1050.00,
        'duration_days': 6,
        'max_passengers': 16,
        'includes': 'Flights\nBoutique hotel\nEiffel Tower tickets\nLouvre admission\nSeine cruise',
        'excludes': 'Meals\nShopping\nOptional tours',
        'featured': True,
        'is_active': True
    }
]

# Hotel packages for Hotel tab
hotel_packages = [
    {
        'name': 'The Plaza, New York',
        'tour_type': 'business',
        'description': 'Stay at the iconic Plaza Hotel in the heart of Manhattan. Luxury accommodations with world-class service and prime location.',
        'short_description': 'Iconic luxury in the heart of Manhattan.',
        'price': 450.00,
        'duration_days': 3,
        'max_passengers': 2,
        'includes': 'Luxury suite\nDaily breakfast\nConcierge service\nFitness center\nWiFi',
        'excludes': 'Airport transfers\nMeals (except breakfast)\nSpa services',
        'featured': False,
        'is_active': True
    },
    {
        'name': 'Grand Hotel Europe, London',
        'tour_type': 'business',
        'description': 'Experience British elegance at its finest with premium accommodations in central London.',
        'short_description': 'British elegance in the heart of London.',
        'price': 380.00,
        'duration_days': 4,
        'max_passengers': 2,
        'includes': 'Premium room\nEnglish breakfast\nButler service\nAfternoon tea\nGym access',
        'excludes': 'Transportation\nDinner\nSightseeing tours',
        'featured': False,
        'is_active': True
    }
]

# Transport packages for Transport tab
transport_packages = [
    {
        'name': 'Caravan Trip Package',
        'tour_type': 'group',
        'description': 'Adventure across multiple countries with our comfortable caravan tours. Perfect for those who love road trips and scenic routes.',
        'short_description': 'Multi-country adventure on wheels with scenic routes.',
        'price': 680.00,
        'duration_days': 10,
        'max_passengers': 8,
        'includes': 'Caravan rental\nFuel\nCamping fees\nRoute planning\nRoadside assistance',
        'excludes': 'Food and drinks\nPersonal items\nOptional activities',
        'featured': False,
        'is_active': True
    },
    {
        'name': 'Luxury Coach Tour',
        'tour_type': 'group',
        'description': 'Travel in comfort with our luxury coach tours featuring panoramic windows, reclining seats, and onboard refreshments.',
        'short_description': 'Comfort meets adventure in our premium coach experience.',
        'price': 520.00,
        'duration_days': 7,
        'max_passengers': 25,
        'includes': 'Luxury coach\nProfessional driver\nOnboard refreshments\nWiFi\nReclining seats',
        'excludes': 'Accommodation\nMeals\nSightseeing fees',
        'featured': False,
        'is_active': True
    }
]

# Combine all packages
all_packages = tour_packages + hotel_packages + transport_packages

# Delete existing tours to avoid duplicates
AirTicketTour.objects.all().delete()

# Create the tour packages
created_count = 0
for package_data in all_packages:
    try:
        tour = AirTicketTour.objects.create(**package_data)
        print(f"✅ Created: {tour.name} - ${tour.price}")
        created_count += 1
    except Exception as e:
        print(f"❌ Error creating {package_data['name']}: {e}")

print(f"\n🎉 Successfully created {created_count} tour packages!")
print(f"\n📋 Package breakdown:")
print(f"- Tour Packages: 4 (Greece, Italy, Dubai, Paris)")
print(f"- Hotel Packages: 2 (Plaza NY, Grand London)")
print(f"- Transport Packages: 2 (Caravan, Luxury Coach)")
print(f"\n🚀 Admin URL: http://localhost:8001/admin/tourism/airtickettour/")
print(f"🔗 API URL: http://localhost:8001/api/airticket/tours/")
