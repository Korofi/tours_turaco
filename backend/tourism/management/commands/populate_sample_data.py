from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tourism.models import (
    Category, Destination, Tour, Activity, Resort, TourGuide, 
    Service, ShopItem, Blog, Gallery, Pricing, FAQ
)
from decimal import Decimal
import random


class Command(BaseCommand):
    help = 'Populate the database with sample tourism data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to populate sample data...'))

        # Create categories
        categories_data = [
            ('Adventure Tourism', 'Thrilling outdoor activities and extreme sports'),
            ('Cultural Tourism', 'Experience local culture, history, and traditions'),
            ('Beach Tourism', 'Relaxing beach destinations and water activities'),
            ('Mountain Tourism', 'Mountain adventures and scenic landscapes'),
            ('City Tourism', 'Urban exploration and city attractions'),
            ('Wildlife Tourism', 'Wildlife watching and nature experiences'),
            ('Luxury Tourism', 'Premium and luxury travel experiences'),
            ('Budget Tourism', 'Affordable travel options'),
            ('Food Tourism', 'Culinary experiences and local cuisine'),
            ('Wellness Tourism', 'Health, wellness, and spa experiences'),
        ]

        categories = []
        for name, description in categories_data:
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {name}')

        # Create destinations
        destinations_data = [
            {
                'name': 'Serengeti National Park',
                'category': categories[5],  # Wildlife
                'description': 'World-famous national park known for the Great Migration and abundant wildlife.',
                'short_description': 'Iconic African safari destination with incredible wildlife.',
                'country': 'Tanzania',
                'city': 'Serengeti',
                'price': Decimal('1200.00'),
                'difficulty': 'moderate',
                'duration_days': 4,
                'featured': True,
            },
            {
                'name': 'Mount Kilimanjaro',
                'category': categories[3],  # Mountain
                'description': 'Africa\'s highest peak offering challenging climbs and stunning views.',
                'short_description': 'Challenge yourself with Africa\'s highest mountain.',
                'country': 'Tanzania',
                'city': 'Moshi',
                'price': Decimal('2500.00'),
                'difficulty': 'hard',
                'duration_days': 7,
                'featured': True,
            },
            {
                'name': 'Zanzibar Beach',
                'category': categories[2],  # Beach
                'description': 'Paradise island with white sandy beaches and crystal clear waters.',
                'short_description': 'Tropical paradise with pristine beaches.',
                'country': 'Tanzania',
                'city': 'Zanzibar',
                'price': Decimal('800.00'),
                'difficulty': 'easy',
                'duration_days': 5,
                'featured': True,
            },
            {
                'name': 'Ngorongoro Crater',
                'category': categories[5],  # Wildlife
                'description': 'UNESCO World Heritage site with incredible wildlife diversity.',
                'short_description': 'Natural wonder with diverse wildlife.',
                'country': 'Tanzania',
                'city': 'Ngorongoro',
                'price': Decimal('950.00'),
                'difficulty': 'easy',
                'duration_days': 2,
                'featured': False,
            },
            {
                'name': 'Stone Town',
                'category': categories[1],  # Cultural
                'description': 'Historic town with rich cultural heritage and architecture.',
                'short_description': 'Historic cultural center of Zanzibar.',
                'country': 'Tanzania',
                'city': 'Zanzibar',
                'price': Decimal('400.00'),
                'difficulty': 'easy',
                'duration_days': 2,
                'featured': False,
            },
        ]

        destinations = []
        for dest_data in destinations_data:
            destination, created = Destination.objects.get_or_create(
                name=dest_data['name'],
                defaults=dest_data
            )
            destinations.append(destination)
            if created:
                self.stdout.write(f'Created destination: {dest_data["name"]}')

        # Create tours
        tours_data = [
            {
                'name': 'Ultimate Safari Adventure',
                'tour_type': 'adventure',
                'description': 'Experience the best of Tanzania\'s wildlife in this comprehensive safari tour.',
                'short_description': 'Complete safari experience across multiple parks.',
                'price': Decimal('3500.00'),
                'duration_days': 10,
                'duration_nights': 9,
                'includes': 'All meals, accommodation, game drives, park fees',
                'itinerary': 'Day 1-3: Serengeti, Day 4-6: Ngorongoro, Day 7-10: Tarangire',
                'departure_location': 'Arusha Airport',
                'return_location': 'Arusha Airport',
                'featured': True,
            },
            {
                'name': 'Kilimanjaro Climbing Expedition',
                'tour_type': 'adventure',
                'description': 'Conquer Africa\'s highest peak with experienced guides.',
                'short_description': 'Ultimate mountain climbing challenge.',
                'price': Decimal('2800.00'),
                'duration_days': 8,
                'duration_nights': 7,
                'includes': 'Guide, porters, camping equipment, meals',
                'itinerary': 'Day 1: Machame Gate to Machame Camp, Day 2-7: Summit ascent',
                'departure_location': 'Moshi',
                'return_location': 'Moshi',
                'featured': True,
            },
            {
                'name': 'Zanzibar Cultural & Beach Tour',
                'tour_type': 'cultural',
                'description': 'Combine cultural exploration with beach relaxation.',
                'short_description': 'Perfect blend of culture and relaxation.',
                'price': Decimal('1200.00'),
                'duration_days': 6,
                'duration_nights': 5,
                'includes': 'Hotel, cultural tours, spice tour, beach activities',
                'itinerary': 'Day 1-2: Stone Town, Day 3-6: Beach resort',
                'departure_location': 'Zanzibar Airport',
                'return_location': 'Zanzibar Airport',
                'featured': False,
            },
        ]

        tours = []
        for tour_data in tours_data:
            tour, created = Tour.objects.get_or_create(
                name=tour_data['name'],
                defaults=tour_data
            )
            if created:
                # Add destinations to tours
                if 'Safari' in tour.name:
                    tour.destinations.add(destinations[0], destinations[3])  # Serengeti, Ngorongoro
                elif 'Kilimanjaro' in tour.name:
                    tour.destinations.add(destinations[1])  # Kilimanjaro
                elif 'Zanzibar' in tour.name:
                    tour.destinations.add(destinations[2], destinations[4])  # Zanzibar Beach, Stone Town
                
                tours.append(tour)
                self.stdout.write(f'Created tour: {tour_data["name"]}')

        # Create activities
        activities_data = [
            {
                'name': 'Game Drive Safari',
                'activity_type': 'outdoor',
                'description': 'Professional guided game drive through the national park.',
                'short_description': 'Spot the Big Five on a guided safari.',
                'price': Decimal('150.00'),
                'duration_hours': Decimal('8.0'),
                'max_participants': 6,
                'featured': True,
            },
            {
                'name': 'Scuba Diving',
                'activity_type': 'water',
                'description': 'Explore the underwater world with certified instructors.',
                'short_description': 'Discover marine life in crystal clear waters.',
                'price': Decimal('75.00'),
                'duration_hours': Decimal('4.0'),
                'max_participants': 8,
                'featured': True,
            },
            {
                'name': 'Cultural Village Tour',
                'activity_type': 'cultural',
                'description': 'Visit local villages and experience traditional life.',
                'short_description': 'Authentic cultural immersion experience.',
                'price': Decimal('45.00'),
                'duration_hours': Decimal('6.0'),
                'max_participants': 15,
                'featured': False,
            },
        ]

        activities = []
        for activity_data in activities_data:
            activity, created = Activity.objects.get_or_create(
                name=activity_data['name'],
                defaults=activity_data
            )
            if created:
                # Add destinations to activities
                if 'Safari' in activity.name:
                    activity.destinations.add(destinations[0], destinations[3])
                elif 'Scuba' in activity.name:
                    activity.destinations.add(destinations[2])
                elif 'Cultural' in activity.name:
                    activity.destinations.add(destinations[4])
                
                activities.append(activity)
                self.stdout.write(f'Created activity: {activity_data["name"]}')

        # Create resorts
        resorts_data = [
            {
                'name': 'Serengeti Safari Lodge',
                'destination': destinations[0],
                'description': 'Luxury safari lodge overlooking the Serengeti plains.',
                'short_description': 'Luxury accommodation in the heart of Serengeti.',
                'address': 'Central Serengeti, Tanzania',
                'star_rating': 5,
                'price_per_night': Decimal('450.00'),
                'total_rooms': 50,
                'amenities': 'Spa, Restaurant, Game viewing deck, Wi-Fi',
                'check_in_time': '14:00',
                'check_out_time': '11:00',
                'featured': True,
            },
            {
                'name': 'Zanzibar Beach Resort',
                'destination': destinations[2],
                'description': 'Beachfront resort with stunning ocean views.',
                'short_description': 'Paradise beachfront resort.',
                'address': 'Nungwi Beach, Zanzibar',
                'star_rating': 4,
                'price_per_night': Decimal('280.00'),
                'total_rooms': 100,
                'amenities': 'Pool, Beach access, Restaurant, Spa, Dive center',
                'check_in_time': '15:00',
                'check_out_time': '12:00',
                'featured': True,
            },
        ]

        for resort_data in resorts_data:
            resort, created = Resort.objects.get_or_create(
                name=resort_data['name'],
                defaults=resort_data
            )
            if created:
                self.stdout.write(f'Created resort: {resort_data["name"]}')

        # Create tour guides
        tour_guides_data = [
            {
                'first_name': 'John',
                'last_name': 'Mwangi',
                'bio': 'Experienced safari guide with 15 years of experience in East African wildlife.',
                'experience_years': 15,
                'languages': 'en,sw',
                'contact_email': 'john.mwangi@tourism.com',
                'hourly_rate': Decimal('25.00'),
                'daily_rate': Decimal('150.00'),
                'certifications': 'Wildlife Guide Certification, First Aid Certified',
            },
            {
                'first_name': 'Amina',
                'last_name': 'Hassan',
                'bio': 'Cultural heritage specialist and certified mountain guide.',
                'experience_years': 12,
                'languages': 'en,ar,sw',
                'contact_email': 'amina.hassan@tourism.com',
                'hourly_rate': Decimal('30.00'),
                'daily_rate': Decimal('180.00'),
                'certifications': 'Mountain Guide Certification, Cultural Heritage Specialist',
            },
        ]

        for guide_data in tour_guides_data:
            guide, created = TourGuide.objects.get_or_create(
                first_name=guide_data['first_name'],
                last_name=guide_data['last_name'],
                defaults=guide_data
            )
            if created:
                guide.specializations.add(categories[0], categories[5])  # Adventure, Wildlife
                guide.destinations.add(destinations[0], destinations[1])
                self.stdout.write(f'Created tour guide: {guide.get_full_name()}')

        # Create services
        services_data = [
            {
                'name': 'Airport Transfer',
                'service_type': 'transport',
                'description': 'Comfortable airport transfer service to your hotel.',
                'short_description': 'Reliable airport transportation.',
                'price': Decimal('35.00'),
                'duration': 'per trip',
                'features': 'Professional driver, Air conditioning, On-time guarantee',
                'featured': True,
            },
            {
                'name': 'Equipment Rental',
                'service_type': 'equipment',
                'description': 'Rent climbing and camping equipment for your adventure.',
                'short_description': 'High-quality equipment rental.',
                'price': Decimal('25.00'),
                'duration': 'per day',
                'features': 'Quality equipment, Delivery service, Insurance included',
                'featured': False,
            },
        ]

        for service_data in services_data:
            service, created = Service.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
            if created:
                self.stdout.write(f'Created service: {service_data["name"]}')

        # Create shop items
        shop_items_data = [
            {
                'name': 'Tanzania Safari T-Shirt',
                'category': categories[0],
                'item_type': 'clothing',
                'description': 'High-quality cotton t-shirt with safari design.',
                'short_description': 'Comfortable safari-themed t-shirt.',
                'price': Decimal('25.00'),
                'stock_quantity': 50,
                'sku': 'TSHIRT-SAF-001',
                'featured': True,
            },
            {
                'name': 'Handcrafted Maasai Jewelry',
                'category': categories[1],
                'item_type': 'souvenir',
                'description': 'Authentic handmade jewelry by local Maasai artisans.',
                'short_description': 'Authentic Maasai cultural jewelry.',
                'price': Decimal('45.00'),
                'stock_quantity': 25,
                'sku': 'JEWELRY-MAAS-001',
                'featured': True,
            },
        ]

        for item_data in shop_items_data:
            item, created = ShopItem.objects.get_or_create(
                sku=item_data['sku'],
                defaults=item_data
            )
            if created:
                self.stdout.write(f'Created shop item: {item_data["name"]}')

        # Create pricing plans
        pricing_data = [
            {
                'name': 'Basic Safari Package',
                'plan_type': 'basic',
                'description': 'Essential safari experience with basic accommodation.',
                'features': 'Game drives, Basic lodge, Meals included, Transportation',
                'price': Decimal('800.00'),
                'duration': 'per person for 3 days',
            },
            {
                'name': 'Premium Safari Package',
                'plan_type': 'premium',
                'description': 'Luxury safari with premium lodges and exclusive experiences.',
                'features': 'Luxury lodges, Private guide, All meals, Balloon safari, Photography session',
                'price': Decimal('2200.00'),
                'duration': 'per person for 5 days',
                'popular': True,
            },
        ]

        for pricing_item_data in pricing_data:
            pricing, created = Pricing.objects.get_or_create(
                name=pricing_item_data['name'],
                defaults=pricing_item_data
            )
            if created:
                self.stdout.write(f'Created pricing plan: {pricing_item_data["name"]}')

        # Create FAQs
        faq_data = [
            {
                'question': 'What is the best time to visit Tanzania for safari?',
                'answer': 'The best time for safari is during the dry season from June to October when wildlife is easier to spot around water sources.',
                'category': categories[5],  # Wildlife
                'order': 1,
            },
            {
                'question': 'Do I need a visa to visit Tanzania?',
                'answer': 'Most visitors need a visa. You can obtain a visa on arrival or apply online before travel. Check with your embassy for specific requirements.',
                'order': 2,
            },
            {
                'question': 'What should I pack for a safari?',
                'answer': 'Pack neutral-colored clothing, comfortable walking shoes, hat, sunscreen, binoculars, camera, and any personal medications.',
                'category': categories[0],  # Adventure
                'order': 3,
            },
        ]

        for faq_item_data in faq_data:
            faq, created = FAQ.objects.get_or_create(
                question=faq_item_data['question'],
                defaults=faq_item_data
            )
            if created:
                self.stdout.write(f'Created FAQ: {faq_item_data["question"][:50]}...')

        # Create a sample blog post (need to get admin user)
        try:
            admin_user = User.objects.get(username='admin')
            blog_data = {
                'title': 'Top 10 Safari Tips for First-Time Visitors',
                'author': admin_user,
                'category': categories[5],  # Wildlife
                'content': '''Planning your first safari can be exciting but overwhelming. Here are our top 10 tips to make your safari experience unforgettable:

1. Pack the right clothing - neutral colors work best
2. Bring quality binoculars for wildlife viewing
3. Respect wildlife and maintain safe distances
4. Listen to your guide's instructions
5. Be patient - wildlife sightings can't be guaranteed
6. Bring extra batteries for your camera
7. Stay hydrated and protect yourself from the sun
8. Learn about local customs and traditions
9. Consider travel insurance
10. Most importantly, enjoy every moment!

A safari is a once-in-a-lifetime experience that will create memories to last forever.''',
                'excerpt': 'Essential tips for first-time safari visitors to make the most of their African adventure.',
                'is_published': True,
                'featured': True,
            }
            
            blog, created = Blog.objects.get_or_create(
                title=blog_data['title'],
                defaults=blog_data
            )
            if created:
                blog.related_destinations.add(destinations[0], destinations[3])
                self.stdout.write(f'Created blog post: {blog_data["title"]}')
        except User.DoesNotExist:
            self.stdout.write(self.style.WARNING('Admin user not found. Skipping blog creation.'))

        self.stdout.write(self.style.SUCCESS('Sample data population completed!'))
