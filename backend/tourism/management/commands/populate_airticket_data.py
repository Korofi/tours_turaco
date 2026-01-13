from django.core.management.base import BaseCommand
from django.utils import timezone
from tourism.models import (
    AirTicketHeroSlide, AirTicketDestination, AirTicketCategory, 
    AirTicketAboutSection, AirTicketTour, AirTicketGallery, 
    AirTicketAgent, AirTicketService, AirTicketContact, 
    AirTicketTestimonial, AirTicketBrand, AirTicketBlogPost
)


class Command(BaseCommand):
    help = 'Populate sample AirTicket data for HomeThree page'

    def handle(self, *args, **options):
        self.stdout.write('Populating AirTicket sample data...')

        # Create Hero Slides
        self.create_hero_slides()
        
        # Create Destinations
        self.create_destinations()
        
        # Create Categories
        self.create_categories()
        
        # Create About Section
        self.create_about_section()
        
        # Create Tours
        self.create_tours()
        
        # Create Agents
        self.create_agents()
        
        # Create Services
        self.create_services()
        
        # Create Contact Section
        self.create_contact()
        
        # Create Testimonials
        self.create_testimonials()
        
        # Create Brands
        self.create_brands()
        
        # Create Blog Posts
        self.create_blog_posts()

        self.stdout.write(
            self.style.SUCCESS('Successfully populated AirTicket data!')
        )

    def create_hero_slides(self):
        slides = [
            {
                'title': 'Fly Anywhere, Anytime',
                'subtitle': 'Best Flight Deals',
                'description': 'Discover amazing destinations with our exclusive flight offers. Book now and save up to 40% on your next adventure.',
                'order': 1
            },
            {
                'title': 'Premium Travel Experience',
                'subtitle': 'Luxury Flights',
                'description': 'Experience comfort and luxury with our premium airline partners. First-class service at affordable prices.',
                'order': 2
            }
        ]
        
        for slide_data in slides:
            slide, created = AirTicketHeroSlide.objects.get_or_create(
                title=slide_data['title'],
                defaults=slide_data
            )
            if created:
                self.stdout.write(f'Created hero slide: {slide.title}')

    def create_destinations(self):
        destinations = [
            {
                'name': 'Paris, France',
                'city': 'Paris',
                'country': 'France',
                'airport_code': 'CDG',
                'destination_type': 'international',
                'starting_price': 599.99,
                'featured': True,
                'description': 'The City of Light awaits with its iconic landmarks, world-class cuisine, and romantic atmosphere.'
            },
            {
                'name': 'Tokyo, Japan',
                'city': 'Tokyo',
                'country': 'Japan',
                'airport_code': 'NRT',
                'destination_type': 'international',
                'starting_price': 899.99,
                'featured': True,
                'description': 'Experience the perfect blend of traditional culture and modern innovation in Japan\'s capital.'
            },
            {
                'name': 'New York, USA',
                'city': 'New York',
                'country': 'USA',
                'airport_code': 'JFK',
                'destination_type': 'international',
                'starting_price': 499.99,
                'featured': True,
                'description': 'The city that never sleeps offers endless entertainment, culture, and opportunities.'
            }
        ]
        
        for dest_data in destinations:
            dest, created = AirTicketDestination.objects.get_or_create(
                name=dest_data['name'],
                defaults=dest_data
            )
            if created:
                self.stdout.write(f'Created destination: {dest.name}')

    def create_categories(self):
        categories = [
            {
                'name': 'Economy Class',
                'price_range': '$200 - $800',
                'features': 'Standard seating\nMeal service\nEntertainment system\nBaggage allowance',
                'order': 1
            },
            {
                'name': 'Business Class',
                'price_range': '$800 - $2500',
                'features': 'Premium seating\nGourmet meals\nPriority boarding\nExtra baggage\nLounge access',
                'order': 2
            },
            {
                'name': 'First Class',
                'price_range': '$2500 - $8000',
                'features': 'Luxury suites\nPersonal service\nFine dining\nPremium lounges\nChauffeur service',
                'order': 3
            }
        ]
        
        for cat_data in categories:
            category, created = AirTicketCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'Created category: {category.name}')

    def create_about_section(self):
        about_data = {
            'title': 'Your Trusted Flight Partner',
            'subtitle': 'About Our Service',
            'description': 'We are dedicated to providing you with the best flight booking experience. With over 15 years in the industry, we have established partnerships with leading airlines worldwide to offer you competitive prices and exceptional service.',
            'feature1_icon': 'fas fa-plane',
            'feature1_title': '500+ Airlines',
            'feature1_description': 'Partnership with major airlines worldwide',
            'feature2_icon': 'fas fa-shield-alt',
            'feature2_title': 'Secure Booking',
            'feature2_description': 'Safe and secure payment processing',
            'feature3_icon': 'fas fa-clock',
            'feature3_title': '24/7 Support',
            'feature3_description': 'Round-the-clock customer assistance',
            'button_text': 'Learn More',
            'button_link': '/about'
        }
        
        about_section, created = AirTicketAboutSection.objects.get_or_create(
            defaults=about_data
        )
        if created:
            self.stdout.write('Created about section')

    def create_tours(self):
        tours = [
            {
                'name': 'European Grand Tour',
                'tour_type': 'multi_city',
                'price': 2499.99,
                'duration_days': 14,
                'max_passengers': 20,
                'featured': True,
                'description': 'Visit 7 European capitals in 14 days with our comprehensive tour package.',
                'includes': 'Round-trip flights\nHotel accommodations\nDaily breakfast\nGuided tours\nAirport transfers'
            },
            {
                'name': 'Asian Adventure',
                'tour_type': 'adventure',
                'price': 1899.99,
                'duration_days': 10,
                'max_passengers': 15,
                'featured': True,
                'description': 'Explore the wonders of Asia with visits to Thailand, Vietnam, and Cambodia.',
                'includes': 'All flights\nAccommodation\nMeals\nLocal guides\nActivities'
            }
        ]
        
        for tour_data in tours:
            tour, created = AirTicketTour.objects.get_or_create(
                name=tour_data['name'],
                defaults=tour_data
            )
            if created:
                self.stdout.write(f'Created tour: {tour.name}')

    def create_agents(self):
        agents = [
            {
                'name': 'Sarah Johnson',
                'position': 'Senior Travel Consultant',
                'experience_years': 8,
                'bio': 'Sarah specializes in international travel and has helped thousands of clients plan their perfect trips.',
                'email': 'sarah@airticket.com',
                'specialties': 'Europe, Asia, Luxury Travel',
                'featured': True,
                'order': 1
            },
            {
                'name': 'Michael Chen',
                'position': 'Flight Specialist',
                'experience_years': 6,
                'bio': 'Michael is an expert in finding the best flight deals and optimizing travel routes.',
                'email': 'michael@airticket.com',
                'specialties': 'Asia-Pacific, Budget Travel, Business Travel',
                'featured': True,
                'order': 2
            }
        ]
        
        for agent_data in agents:
            agent, created = AirTicketAgent.objects.get_or_create(
                name=agent_data['name'],
                defaults=agent_data
            )
            if created:
                self.stdout.write(f'Created agent: {agent.name}')

    def create_services(self):
        services = [
            {
                'name': 'Flight Booking',
                'description': 'Book flights to destinations worldwide with our easy-to-use platform.',
                'short_description': 'Worldwide flight reservations',
                'icon_class': 'fas fa-plane',
                'features': 'Real-time availability\nCompetitive prices\nInstant confirmation\nMultiple airlines',
                'order': 1
            },
            {
                'name': 'Travel Insurance',
                'description': 'Protect your trip with comprehensive travel insurance coverage.',
                'short_description': 'Complete travel protection',
                'icon_class': 'fas fa-shield-alt',
                'features': 'Trip cancellation\nMedical coverage\nLuggage protection\n24/7 assistance',
                'order': 2
            },
            {
                'name': 'Airport Transfers',
                'description': 'Convenient and reliable airport transfer services in major cities.',
                'short_description': 'Door-to-door transfers',
                'icon_class': 'fas fa-car',
                'features': 'Professional drivers\nComfortable vehicles\nFixed prices\nFlight monitoring',
                'order': 3
            }
        ]
        
        for service_data in services:
            service, created = AirTicketService.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
            if created:
                self.stdout.write(f'Created service: {service.name}')

    def create_contact(self):
        contact_data = {
            'title': 'Get in Touch',
            'subtitle': 'Contact Us',
            'description': 'Ready to book your next flight? Our friendly team is here to help you find the best deals and plan your perfect trip.',
            'phone': '+1-800-FLY-NOW',
            'email': 'contact@airticket.com',
            'address': '123 Travel Street, Aviation City, AC 12345',
            'office_hours': 'Mon-Fri 8AM-8PM, Sat-Sun 9AM-5PM'
        }
        
        contact, created = AirTicketContact.objects.get_or_create(
            defaults=contact_data
        )
        if created:
            self.stdout.write('Created contact section')

    def create_testimonials(self):
        testimonials = [
            {
                'customer_name': 'Emily Rodriguez',
                'customer_title': 'Business Executive',
                'testimonial_text': 'AirTicket made booking my business trips so easy! Great prices and excellent customer service.',
                'rating': 5,
                'trip_destination': 'London, UK',
                'featured': True
            },
            {
                'customer_name': 'David Kim',
                'customer_title': 'Travel Blogger',
                'testimonial_text': 'I\'ve used AirTicket for multiple international trips. They always find the best deals and the booking process is seamless.',
                'rating': 5,
                'trip_destination': 'Tokyo, Japan',
                'featured': True
            }
        ]
        
        for testimonial_data in testimonials:
            testimonial, created = AirTicketTestimonial.objects.get_or_create(
                customer_name=testimonial_data['customer_name'],
                defaults=testimonial_data
            )
            if created:
                self.stdout.write(f'Created testimonial: {testimonial.customer_name}')

    def create_brands(self):
        brands = [
            {
                'name': 'Emirates',
                'brand_type': 'airline',
                'description': 'Premium airline service to the Middle East and beyond',
                'website_url': 'https://emirates.com',
                'order': 1
            },
            {
                'name': 'Singapore Airlines',
                'brand_type': 'airline',
                'description': 'Award-winning airline known for exceptional service',
                'website_url': 'https://singaporeair.com',
                'order': 2
            },
            {
                'name': 'Lufthansa',
                'brand_type': 'airline',
                'description': 'German airline with extensive European network',
                'website_url': 'https://lufthansa.com',
                'order': 3
            }
        ]
        
        for brand_data in brands:
            brand, created = AirTicketBrand.objects.get_or_create(
                name=brand_data['name'],
                defaults=brand_data
            )
            if created:
                self.stdout.write(f'Created brand: {brand.name}')

    def create_blog_posts(self):
        blog_posts = [
            {
                'title': '10 Tips for Finding Cheap Flights',
                'excerpt': 'Learn insider secrets to booking affordable flights without compromising on quality.',
                'content': 'Finding cheap flights requires strategy and timing. Here are our top 10 tips...',
                'author': 'Travel Expert',
                'category': 'travel_tips',
                'tags': 'cheap flights, travel tips, booking',
                'featured': True
            },
            {
                'title': 'Best Time to Visit Europe',
                'excerpt': 'Discover the perfect seasons to explore Europe\'s most beautiful destinations.',
                'content': 'Europe offers different experiences throughout the year. Here\'s our guide...',
                'author': 'Destination Specialist',
                'category': 'destinations',
                'tags': 'Europe, travel guide, seasons',
                'featured': True
            }
        ]
        
        for blog_data in blog_posts:
            blog_post, created = AirTicketBlogPost.objects.get_or_create(
                title=blog_data['title'],
                defaults=blog_data
            )
            if created:
                self.stdout.write(f'Created blog post: {blog_post.title}')
