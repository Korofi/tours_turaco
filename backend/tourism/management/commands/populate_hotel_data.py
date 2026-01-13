from django.core.management.base import BaseCommand
from tourism.models import HotelBanner, HotelService, HotelStats


class Command(BaseCommand):
    help = 'Populate sample hotel banner data'

    def handle(self, *args, **options):
        self.stdout.write('Creating hotel banner...')
        
        # Create hotel banner
        banner, created = HotelBanner.objects.get_or_create(
            defaults={
                'title': 'Find your perfect hotel',
                'subtitle': 'Search and compare hotels from hundreds of travel sites',
                'description': 'Discover amazing deals on hotels worldwide with our comprehensive search engine.',
                'button_text': 'Search Hotels',
                'is_active': True
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Hotel banner created successfully'))
        else:
            self.stdout.write(self.style.WARNING('Hotel banner already exists'))

        # Create hotel services
        services_data = [
            {
                'title': 'Best Price Guarantee',
                'description': 'We guarantee the best prices for your hotel bookings. Find it cheaper elsewhere and we\'ll match it.',
                'short_description': 'Guaranteed best prices on all hotel bookings',
                'icon_class': 'fas fa-dollar-sign',
                'color_class': 'success',
                'featured': True,
                'order': 1
            },
            {
                'title': 'Free WiFi',
                'description': 'Stay connected with complimentary high-speed WiFi available at most of our partner hotels.',
                'short_description': 'Complimentary high-speed internet access',
                'icon_class': 'fas fa-wifi',
                'color_class': 'info',
                'featured': True,
                'order': 2
            },
            {
                'title': '24/7 Customer Support',
                'description': 'Our dedicated support team is available round the clock to assist you with your booking needs.',
                'short_description': 'Round-the-clock customer assistance',
                'icon_class': 'fas fa-phone',
                'color_class': 'primary',
                'featured': True,
                'order': 3
            },
            {
                'title': 'Premium Amenities',
                'description': 'Enjoy luxury amenities including swimming pools, spa services, and fitness centers.',
                'short_description': 'Access to premium hotel facilities',
                'icon_class': 'fas fa-swimming-pool',
                'color_class': 'info',
                'featured': True,
                'order': 4
            },
            {
                'title': 'Complimentary Breakfast',
                'description': 'Start your day right with delicious complimentary breakfast at selected hotels.',
                'short_description': 'Free breakfast at participating hotels',
                'icon_class': 'fas fa-coffee',
                'color_class': 'warning',
                'featured': True,
                'order': 5
            },
            {
                'title': 'Flexible Booking',
                'description': 'Enjoy flexible booking options with free cancellation available on most reservations.',
                'short_description': 'Free cancellation on most bookings',
                'icon_class': 'fas fa-calendar-alt',
                'color_class': 'success',
                'featured': True,
                'order': 6
            }
        ]

        self.stdout.write('Creating hotel services...')
        created_count = 0
        for service_data in services_data:
            service, created = HotelService.objects.get_or_create(
                title=service_data['title'],
                defaults=service_data
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created_count} hotel services'))

        # Create hotel stats
        stats_data = [
            {
                'label': 'Hotels Available',
                'value': '50,000+',
                'description': 'Worldwide hotel partners',
                'icon_class': 'fas fa-bed',
                'order': 1
            },
            {
                'label': 'Happy Customers',
                'value': '1M+',
                'description': 'Satisfied travelers',
                'icon_class': 'fas fa-users',
                'order': 2
            },
            {
                'label': 'Countries Covered',
                'value': '195',
                'description': 'Global destinations',
                'icon_class': 'fas fa-globe',
                'order': 3
            },
            {
                'label': 'Average Rating',
                'value': '4.8/5',
                'description': 'Customer satisfaction',
                'icon_class': 'fas fa-star',
                'order': 4
            }
        ]

        self.stdout.write('Creating hotel stats...')
        stats_created_count = 0
        for stat_data in stats_data:
            stat, created = HotelStats.objects.get_or_create(
                label=stat_data['label'],
                defaults=stat_data
            )
            if created:
                stats_created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Created {stats_created_count} hotel stats'))
        self.stdout.write(self.style.SUCCESS('Hotel data population completed!'))
