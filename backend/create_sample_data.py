#!/usr/bin/env python3
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from tourism.models import Category, HeroSlide

# Create Categories with existing images
categories_data = [
    {"name": "Adventure Tours", "slug": "adventure-tours", "image": "categories/adventure.jpg", "description": "Thrilling adventure experiences"},
    {"name": "Beach & Island", "slug": "beach-island", "image": "categories/beach.jpg", "description": "Relaxing beach destinations"},
    {"name": "Cultural Tours", "slug": "cultural-tours", "image": "categories/cultural.png", "description": "Immersive cultural experiences"},
    {"name": "City Tours", "slug": "city-tours", "image": "categories/city-tour.png", "description": "Urban exploration tours"},
    {"name": "Safari & Wildlife", "slug": "safari-wildlife", "image": "categories/safari.jpg", "description": "Wildlife safari adventures"},
    {"name": "Mountain Tours", "slug": "mountain-tours", "image": "categories/mountain.jpg", "description": "Mountain climbing experiences"},
    {"name": "Marine Conservation", "slug": "marine-conservation", "image": "categories/marine-conv.webp", "description": "Marine conservation tours"},
]

# Create categories
for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        slug=cat_data["slug"],
        defaults={
            "name": cat_data["name"],
            "image": cat_data["image"],
            "description": cat_data["description"]
        }
    )
    if created:
        print(f"Created category: {category.name}")

# Create Hero Slides with existing images
hero_slides_data = [
    {"title": "Amazing Tanzania", "subtitle": "Discover the beauty of Tanzania", "background_image": "hero_slides/amazing-tz-min.png"},
    {"title": "Kilimanjaro Adventure", "subtitle": "Climb Africa's highest peak", "background_image": "hero_slides/Group_hiking_up_Kilimanjaro__tanzania.webp"},
    {"title": "Safari Experience", "subtitle": "Wildlife safari adventures", "background_image": "hero_slides/safari-slider.webp"},
    {"title": "Beach Paradise", "subtitle": "Tropical beach destinations", "background_image": "hero_slides/beach-slider.webp"},
    {"title": "Arusha Tours", "subtitle": "Explore Northern Tanzania", "background_image": "hero_slides/arusha-slider.webp"},
]

# Create hero slides
for slide_data in hero_slides_data:
    hero_slide, created = HeroSlide.objects.get_or_create(
        title=slide_data["title"],
        defaults={
            "subtitle": slide_data["subtitle"],
            "background_image": slide_data["background_image"],
            "is_active": True
        }
    )
    if created:
        print(f"Created hero slide: {hero_slide.title}")

print("Sample data created successfully!")
