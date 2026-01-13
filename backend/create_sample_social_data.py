#!/usr/bin/env python
"""
Script to create sample social media data for testing
"""
import os
import sys
import django
from datetime import datetime, timezone

# Setup Django
sys.path.append('/home/said-ahmed/Desktop/tours/backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from tourism.models import SocialMediaLink, SocialMediaPost

def create_sample_data():
    """Create sample social media links and posts"""
    
    # Create sample social media links
    social_links_data = [
        {
            'name': 'Facebook Page',
            'platform': 'facebook',
            'url': 'https://facebook.com/tourm',
            'order': 1,
            'is_active': True
        },
        {
            'name': 'Instagram Profile',
            'platform': 'instagram', 
            'url': 'https://instagram.com/tourm',
            'order': 2,
            'is_active': True
        },
        {
            'name': 'Twitter Account',
            'platform': 'twitter',
            'url': 'https://twitter.com/tourm',
            'order': 3,
            'is_active': True
        },
        {
            'name': 'YouTube Channel',
            'platform': 'youtube',
            'url': 'https://youtube.com/@tourm',
            'order': 4,
            'is_active': True
        },
        {
            'name': 'LinkedIn Company',
            'platform': 'linkedin',
            'url': 'https://linkedin.com/company/tourm',
            'order': 5,
            'is_active': True
        }
    ]
    
    # Create social media links
    for link_data in social_links_data:
        social_link, created = SocialMediaLink.objects.get_or_create(
            platform=link_data['platform'],
            defaults=link_data
        )
        if created:
            print(f"Created social media link: {social_link.name}")
        else:
            print(f"Social media link already exists: {social_link.name}")
    
    # Create sample social media posts
    social_posts_data = [
        {
            'title': 'Beautiful sunset at Bali Beach',
            'platform': 'instagram',
            'post_url': 'https://instagram.com/p/sample1',
            'is_featured': True,
            'order': 1,
            'posted_date': datetime(2024, 1, 15, 18, 30, tzinfo=timezone.utc)
        },
        {
            'title': 'Mountain hiking adventure',
            'platform': 'instagram', 
            'post_url': 'https://instagram.com/p/sample2',
            'is_featured': True,
            'order': 2,
            'posted_date': datetime(2024, 1, 20, 10, 15, tzinfo=timezone.utc)
        },
        {
            'title': 'City tour highlights',
            'platform': 'instagram',
            'post_url': 'https://instagram.com/p/sample3',
            'is_featured': False,
            'order': 3,
            'posted_date': datetime(2024, 1, 25, 14, 45, tzinfo=timezone.utc)
        },
        {
            'title': 'Cultural experience video',
            'platform': 'youtube',
            'post_url': 'https://youtube.com/watch?v=sample1',
            'is_featured': True,
            'order': 4,
            'posted_date': datetime(2024, 1, 28, 16, 20, tzinfo=timezone.utc)
        },
        {
            'title': 'Travel tips and guides',
            'platform': 'facebook',
            'post_url': 'https://facebook.com/tourm/posts/sample1',
            'is_featured': False,
            'order': 5,
            'posted_date': datetime(2024, 2, 1, 9, 10, tzinfo=timezone.utc)
        }
    ]
    
    # Create social media posts
    for post_data in social_posts_data:
        social_post, created = SocialMediaPost.objects.get_or_create(
            title=post_data['title'],
            platform=post_data['platform'],
            defaults=post_data
        )
        if created:
            print(f"Created social media post: {social_post.title}")
        else:
            print(f"Social media post already exists: {social_post.title}")
    
    print(f"\nSample data creation completed!")
    print(f"Total Social Media Links: {SocialMediaLink.objects.count()}")
    print(f"Total Social Media Posts: {SocialMediaPost.objects.count()}")
    print(f"Featured Posts: {SocialMediaPost.objects.filter(is_featured=True).count()}")

if __name__ == '__main__':
    create_sample_data()
