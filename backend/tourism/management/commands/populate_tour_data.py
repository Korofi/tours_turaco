"""
Django management command to populate tour data for testing
"""
from django.core.management.base import BaseCommand
from django.core.files import File
from tourism.models import (
    TourHeroSlide, TourDestination, TourCategory, TourAboutSection,
    TourGallery, TourGuideProfile, TourService, TourTestimonial
)
import os
from decimal import Decimal


class Command(BaseCommand):
    help = 'Populate tour data for testing the home-tour page'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to populate tour data...'))

        # Create Tour Hero Slides
        self.create_tour_hero_slides()
        
        # Create Tour About Section
        self.create_tour_about_section()
        
        # Create Tour Categories
        self.create_tour_categories()
        
        # Create Tour Destinations
        self.create_tour_destinations()
        
        # Create Tour Services
        self.create_tour_services()
        
        # Create Tour Guide Profiles
        self.create_tour_guide_profiles()
        
        # Create Tour Testimonials
        self.create_tour_testimonials()

        self.stdout.write(self.style.SUCCESS('Successfully populated tour data!'))

    def create_tour_hero_slides(self):
        self.stdout.write('Creating Tour Hero Slides...')
        
        slides_data = [
            {
                'title': 'Discover Amazing Tours',
                'subtitle': 'Adventure Awaits',
                'description': 'Experience the world\'s most breathtaking destinations with our expertly guided tours. From mountain adventures to cultural explorations, we have it all.',
                'slide_type': 'image',
                'background_image': 'hero_slides/slider3.jpg',
                'primary_button_text': 'Explore Tours',
                'primary_button_link': '/tours',
                'secondary_button_text': 'Learn More',
                'secondary_button_link': '/about',
                'order': 1,
                'is_active': True
            },
            {
                'title': 'Unforgettable Experiences',
                'subtitle': 'Journey of a Lifetime',
                'description': 'Join thousands of satisfied travelers who have discovered the world with us. Professional guides, comfortable accommodations, and memories that last forever.',
                'slide_type': 'image',
                'background_image': 'hero_slides/slider2.jpg',
                'primary_button_text': 'Book Now',
                'primary_button_link': '/booking',
                'secondary_button_text': 'View Packages',
                'secondary_button_link': '/packages',
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Expert-Led Adventures',
                'subtitle': 'Your Gateway to Wonder',
                'description': 'From safari expeditions to mountain climbing, our experienced team ensures every journey is safe, exciting, and unforgettable.',
                'slide_type': 'image',
                'background_image': 'hero_slides/slider4.jpg',
                'primary_button_text': 'Start Adventure',
                'primary_button_link': '/tours',
                'secondary_button_text': 'Contact Us',
                'secondary_button_link': '/contact',
                'order': 3,
                'is_active': True
            }
        ]

        for slide_data in slides_data:
            slide, created = TourHeroSlide.objects.get_or_create(
                title=slide_data['title'],
                defaults=slide_data
            )
            if created:
                self.stdout.write(f'  Created slide: {slide.title}')
            else:
                self.stdout.write(f'  Slide already exists: {slide.title}')

    def create_tour_about_section(self):
        self.stdout.write('Creating Tour About Section...')
        
        about_data = {
            'subtitle': 'About Our Tours',
            'title': 'Experience the World Like Never Before',
            'description': 'With over 25 years of experience in international travel, we specialize in creating unforgettable journeys that combine adventure, culture, and comfort. Our expert guides and carefully curated itineraries ensure every moment of your trip is extraordinary.',
            'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
            'feature1_icon': 'fas fa-map-marked-alt',
            'feature1_title': 'Expert Guides',
            'feature1_description': 'Professional local guides with years of experience',
            'feature2_icon': 'fas fa-shield-alt',
            'feature2_title': 'Safe Travel',
            'feature2_description': 'Your safety is our top priority on every journey',
            'feature3_icon': 'fas fa-star',
            'feature3_title': 'Best Experience',
            'feature3_description': 'Carefully curated experiences for maximum enjoyment',
            'button_text': 'Learn More',
            'button_link': '/about',
            'is_active': True
        }

        about_section, created = TourAboutSection.objects.get_or_create(
            id=1,
            defaults=about_data
        )
        if created:
            self.stdout.write('  Created tour about section')
        else:
            self.stdout.write('  Tour about section already exists')

    def create_tour_categories(self):
        self.stdout.write('Creating Tour Categories...')
        
        categories_data = [
            {
                'name': 'Safari Adventures',
                'slug': 'safari-adventures',
                'description': 'Experience wildlife in their natural habitat with our expertly guided safari tours.',
                'short_description': 'Wildlife safari experiences',
                'price_range': '$1500 - $5000',
                'features': ['Professional guides', 'Game drives', 'Luxury lodges', 'All meals included'],
                'icon_class': 'fas fa-binoculars',
                'order': 1,
                'is_active': True
            },
            {
                'name': 'Mountain Climbing',
                'slug': 'mountain-climbing',
                'description': 'Conquer the world\'s highest peaks with our experienced climbing guides.',
                'short_description': 'Mountain climbing expeditions',
                'price_range': '$2000 - $8000',
                'features': ['Expert guides', 'All equipment', 'Safety gear', 'Base camp accommodation'],
                'icon_class': 'fas fa-mountain',
                'order': 2,
                'is_active': True
            },
            {
                'name': 'Cultural Tours',
                'slug': 'cultural-tours',
                'description': 'Immerse yourself in local cultures and traditions around the world.',
                'short_description': 'Cultural immersion experiences',
                'price_range': '$800 - $3000',
                'features': ['Local guides', 'Cultural activities', 'Traditional meals', 'Authentic experiences'],
                'icon_class': 'fas fa-users',
                'order': 3,
                'is_active': True
            },
            {
                'name': 'Beach Holidays',
                'slug': 'beach-holidays',
                'description': 'Relax and unwind on the world\'s most beautiful beaches.',
                'short_description': 'Tropical beach getaways',
                'price_range': '$1200 - $4000',
                'features': ['Beach resorts', 'Water activities', 'Spa treatments', 'Fine dining'],
                'icon_class': 'fas fa-umbrella-beach',
                'order': 4,
                'is_active': True
            }
        ]

        for category_data in categories_data:
            category, created = TourCategory.objects.get_or_create(
                slug=category_data['slug'],
                defaults=category_data
            )
            if created:
                self.stdout.write(f'  Created category: {category.name}')
            else:
                self.stdout.write(f'  Category already exists: {category.name}')

    def create_tour_destinations(self):
        self.stdout.write('Creating Tour Destinations...')
        
        destinations_data = [
            {
                'name': 'Serengeti National Park',
                'slug': 'serengeti-national-park',
                'city': 'Arusha',
                'country': 'Tanzania',
                'description': 'Experience the Great Migration and witness millions of wildebeest, zebras, and gazelles in their epic journey across the plains.',
                'short_description': 'Home to the Great Migration',
                'starting_price': Decimal('2500.00'),
                'tour_count': 15,
                'best_time_to_visit': 'June to October',
                'popular_activities': ['Game drives', 'Hot air balloon rides', 'Walking safaris', 'Photography tours'],
                'featured': True,
                'is_active': True,
                'order': 1
            },
            {
                'name': 'Mount Kilimanjaro',
                'slug': 'mount-kilimanjaro',
                'city': 'Moshi',
                'country': 'Tanzania',
                'description': 'Climb Africa\'s highest peak and stand on the roof of Africa. Multiple routes available for all skill levels.',
                'short_description': 'Africa\'s highest peak',
                'starting_price': Decimal('1800.00'),
                'tour_count': 8,
                'best_time_to_visit': 'January to March, June to October',
                'popular_activities': ['Mountain climbing', 'Trekking', 'Photography', 'Camping'],
                'featured': True,
                'is_active': True,
                'order': 2
            },
            {
                'name': 'Zanzibar Island',
                'slug': 'zanzibar-island',
                'city': 'Stone Town',
                'country': 'Tanzania',
                'description': 'Discover the spice island with its pristine beaches, historic Stone Town, and rich Swahili culture.',
                'short_description': 'The Spice Island paradise',
                'starting_price': Decimal('1200.00'),
                'tour_count': 12,
                'best_time_to_visit': 'June to October, December to February',
                'popular_activities': ['Beach relaxation', 'Spice tours', 'Snorkeling', 'Cultural tours'],
                'featured': True,
                'is_active': True,
                'order': 3
            },
            {
                'name': 'Ngorongoro Crater',
                'slug': 'ngorongoro-crater',
                'city': 'Ngorongoro',
                'country': 'Tanzania',
                'description': 'Explore the world\'s largest inactive volcanic caldera, home to over 25,000 large animals.',
                'short_description': 'Africa\'s Eden',
                'starting_price': Decimal('2200.00'),
                'tour_count': 10,
                'best_time_to_visit': 'Year-round destination',
                'popular_activities': ['Game drives', 'Crater rim walks', 'Maasai village visits', 'Photography'],
                'featured': True,
                'is_active': True,
                'order': 4
            }
        ]

        for dest_data in destinations_data:
            destination, created = TourDestination.objects.get_or_create(
                slug=dest_data['slug'],
                defaults=dest_data
            )
            if created:
                self.stdout.write(f'  Created destination: {destination.name}')
            else:
                self.stdout.write(f'  Destination already exists: {destination.name}')

    def create_tour_services(self):
        self.stdout.write('Creating Tour Services...')
        
        services_data = [
            {
                'name': 'Accommodation Booking',
                'description': 'We handle all your accommodation needs, from luxury lodges to comfortable hotels.',
                'short_description': 'Hotel and lodge reservations',
                'icon_class': 'fas fa-bed',
                'features': ['Luxury lodges', 'Budget-friendly options', 'Location scouting', '24/7 support'],
                'price': Decimal('150.00'),
                'is_active': True,
                'order': 1
            },
            {
                'name': 'Transportation Services',
                'description': 'Comfortable and safe transportation for all your travel needs.',
                'short_description': 'Ground transportation solutions',
                'icon_class': 'fas fa-car',
                'features': ['Modern vehicles', 'Professional drivers', 'Airport transfers', 'Safari vehicles'],
                'price': Decimal('200.00'),
                'is_active': True,
                'order': 2
            },
            {
                'name': 'Professional Guide Services',
                'description': 'Expert local guides to enhance your travel experience.',
                'short_description': 'Expert local guides',
                'icon_class': 'fas fa-user-tie',
                'features': ['Local expertise', 'Multiple languages', 'Safety certified', 'Cultural insights'],
                'price': Decimal('100.00'),
                'is_active': True,
                'order': 3
            },
            {
                'name': 'Equipment Rental',
                'description': 'High-quality equipment rental for all your adventure needs.',
                'short_description': 'Adventure equipment rental',
                'icon_class': 'fas fa-hiking',
                'features': ['Climbing gear', 'Camping equipment', 'Photography gear', 'Safety equipment'],
                'price': Decimal('75.00'),
                'is_active': True,
                'order': 4
            }
        ]

        for service_data in services_data:
            service, created = TourService.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
            if created:
                self.stdout.write(f'  Created service: {service.name}')
            else:
                self.stdout.write(f'  Service already exists: {service.name}')

    def create_tour_guide_profiles(self):
        self.stdout.write('Creating Tour Guide Profiles...')
        
        guides_data = [
            {
                'name': 'John Mwalimu',
                'position': 'Senior Safari Guide',
                'bio': 'With 15 years of experience in wildlife guiding, John is passionate about conservation and sharing Tanzania\'s natural wonders with visitors.',
                'email': 'john@tourmcompany.com',
                'phone': '+255 123 456 789',
                'experience_years': 15,
                'specialties': ['Wildlife tracking', 'Bird identification', 'Conservation education'],
                'languages': ['English', 'Swahili', 'German'],
                'linkedin_url': 'https://linkedin.com/in/johnmwalimu',
                'featured': True,
                'is_active': True,
                'order': 1
            },
            {
                'name': 'Maria Kilimani',
                'position': 'Mountain Climbing Specialist',
                'bio': 'Maria has successfully guided over 200 climbers to the summit of Kilimanjaro. Her expertise in high-altitude guiding is unmatched.',
                'email': 'maria@tourmcompany.com',
                'phone': '+255 123 456 790',
                'experience_years': 12,
                'specialties': ['High-altitude guiding', 'Safety protocols', 'Mountain rescue'],
                'languages': ['English', 'Swahili', 'French'],
                'facebook_url': 'https://facebook.com/mariakilimani',
                'featured': True,
                'is_active': True,
                'order': 2
            },
            {
                'name': 'Ahmed Hassan',
                'position': 'Cultural Heritage Guide',
                'bio': 'Ahmed specializes in Zanzibar\'s rich cultural heritage and history. He brings stories to life with his engaging storytelling.',
                'email': 'ahmed@tourmcompany.com',
                'phone': '+255 123 456 791',
                'experience_years': 8,
                'specialties': ['Cultural history', 'Architecture', 'Local traditions'],
                'languages': ['English', 'Swahili', 'Arabic'],
                'instagram_url': 'https://instagram.com/ahmedhassan',
                'featured': True,
                'is_active': True,
                'order': 3
            }
        ]

        for guide_data in guides_data:
            guide, created = TourGuideProfile.objects.get_or_create(
                email=guide_data['email'],
                defaults=guide_data
            )
            if created:
                self.stdout.write(f'  Created guide: {guide.name}')
            else:
                self.stdout.write(f'  Guide already exists: {guide.name}')

    def create_tour_testimonials(self):
        self.stdout.write('Creating Tour Testimonials...')
        
        testimonials_data = [
            {
                'customer_name': 'Sarah Johnson',
                'customer_title': 'Travel Blogger',
                'testimonial_text': 'The Serengeti safari was absolutely incredible! Our guide John was knowledgeable and passionate. We saw the Big Five and witnessed the Great Migration. Truly a once-in-a-lifetime experience!',
                'rating': 5,
                'tour_destination': 'Serengeti National Park',
                'tour_date': '2024-08-15',
                'featured': True,
                'is_active': True,
                'order': 1
            },
            {
                'customer_name': 'Michael Chen',
                'customer_title': 'Adventure Enthusiast',
                'testimonial_text': 'Climbing Kilimanjaro with Maria as our guide was amazing. Her expertise and encouragement helped me reach the summit safely. The views from Uhuru Peak were breathtaking!',
                'rating': 5,
                'tour_destination': 'Mount Kilimanjaro',
                'tour_date': '2024-07-22',
                'featured': True,
                'is_active': True,
                'order': 2
            },
            {
                'customer_name': 'Emma Thompson',
                'customer_title': 'Cultural Explorer',
                'testimonial_text': 'Ahmed showed us the hidden gems of Stone Town and shared fascinating stories about Zanzibar\'s history. The spice tour was educational and delicious. Highly recommended!',
                'rating': 5,
                'tour_destination': 'Zanzibar Island',
                'tour_date': '2024-06-10',
                'featured': True,
                'is_active': True,
                'order': 3
            },
            {
                'customer_name': 'Robert Wilson',
                'customer_title': 'Photography Enthusiast',
                'testimonial_text': 'The Ngorongoro Crater tour exceeded all expectations. The wildlife density is incredible and our guide helped us get amazing shots. Professional service from start to finish.',
                'rating': 5,
                'tour_destination': 'Ngorongoro Crater',
                'tour_date': '2024-05-18',
                'featured': True,
                'is_active': True,
                'order': 4
            }
        ]

        for testimonial_data in testimonials_data:
            testimonial, created = TourTestimonial.objects.get_or_create(
                customer_name=testimonial_data['customer_name'],
                tour_destination=testimonial_data['tour_destination'],
                defaults=testimonial_data
            )
            if created:
                self.stdout.write(f'  Created testimonial from: {testimonial.customer_name}')
            else:
                self.stdout.write(f'  Testimonial already exists from: {testimonial.customer_name}')

        self.stdout.write(self.style.SUCCESS('Tour data population completed!'))
