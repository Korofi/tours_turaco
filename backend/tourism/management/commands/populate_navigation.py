from django.core.management.base import BaseCommand
from tourism.models import Navigation


class Command(BaseCommand):
    help = 'Populate default navigation menu items'

    def handle(self, *args, **options):
        # Create main navigation items
        navigation_items = [
            {
                'title': 'Home',
                'url': '/',
                'link_type': 'internal',
                'order': 1,
                'is_active': True
            },
            {
                'title': 'About Us',
                'url': '/about',
                'link_type': 'internal',
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Destination',
                'url': '/destination',
                'link_type': 'internal',
                'order': 3,
                'is_active': True
            },
            {
                'title': 'Service',
                'url': '/service',
                'link_type': 'internal',
                'order': 4,
                'is_active': True
            },
            {
                'title': 'Activities',
                'url': '/activities',
                'link_type': 'internal',
                'order': 5,
                'is_active': True
            },
            {
                'title': 'Pages',
                'url': '',
                'link_type': 'dropdown',
                'order': 6,
                'is_active': True
            },
            {
                'title': 'Blog',
                'url': '/blog',
                'link_type': 'internal',
                'order': 7,
                'is_active': True
            },
            {
                'title': 'Contact Us',
                'url': '/contact',
                'link_type': 'internal',
                'order': 8,
                'is_active': True
            },
        ]

        # Create main navigation items
        for item_data in navigation_items:
            nav_item, created = Navigation.objects.get_or_create(
                title=item_data['title'],
                defaults=item_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created navigation item: {nav_item.title}')
                )
            else:
                self.stdout.write(f'Navigation item already exists: {nav_item.title}')

        # Create dropdown items for "Pages"
        pages_parent = Navigation.objects.get(title='Pages')
        
        pages_subitems = [
            {
                'title': 'Tour Guide',
                'url': '/tour-guide',
                'link_type': 'internal',
                'parent': pages_parent,
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Gallery',
                'url': '/gallery',
                'link_type': 'internal',
                'parent': pages_parent,
                'order': 3,
                'is_active': True
            },
            {
                'title': 'FAQ',
                'url': '/faq',
                'link_type': 'internal',
                'parent': pages_parent,
                'order': 4,
                'is_active': True
            },
            {
                'title': 'Pricing',
                'url': '/pricing',
                'link_type': 'internal',
                'parent': pages_parent,
                'order': 5,
                'is_active': True
            },
        ]

        for item_data in pages_subitems:
            nav_item, created = Navigation.objects.get_or_create(
                title=item_data['title'],
                parent=item_data['parent'],
                defaults=item_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created sub navigation item: {pages_parent.title} > {nav_item.title}')
                )
            else:
                self.stdout.write(f'Sub navigation item already exists: {pages_parent.title} > {nav_item.title}')

        self.stdout.write(
            self.style.SUCCESS('Successfully populated navigation menu items!')
        )
