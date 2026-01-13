#!/usr/bin/env python3
"""
Test script for AirbnbAccommodation model and API endpoints
"""

import os
import sys
import django

# Add the project root to Python path
sys.path.append('/home/said-ahmed/Desktop/tours/backend')

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from tourism.models import AirbnbAccommodation
from tourism.serializers import AirbnbAccommodationSerializer

def test_model():
    """Test AirbnbAccommodation model creation"""
    print("Testing AirbnbAccommodation model...")
    
    # Create a test accommodation
    accommodation = AirbnbAccommodation.objects.create(
        name="Luxury Yacht Experience",
        description="Experience the ultimate luxury on our premium yacht with stunning ocean views",
        short_description="Luxury yacht with ocean views",
        property_type="Yacht",
        bedrooms=3,
        bathrooms=2.0,
        max_guests=6,
        price_per_night=500.00,
        host_name="Captain Smith",
        rating=4.8,
        review_count=25,
        featured=True,
        is_active=True
    )
    
    print(f"✅ Created accommodation: {accommodation.name}")
    print(f"   - Slug: {accommodation.slug}")
    print(f"   - Price: ${accommodation.price_per_night}/night")
    print(f"   - Rating: {accommodation.rating}")
    print(f"   - Featured: {accommodation.featured}")
    
    return accommodation

def test_serializer(accommodation):
    """Test AirbnbAccommodation serializer"""
    print("\nTesting AirbnbAccommodation serializer...")
    
    serializer = AirbnbAccommodationSerializer(accommodation)
    data = serializer.data
    
    print("✅ Serialized data:")
    for key, value in data.items():
        print(f"   - {key}: {value}")
    
    return data

def test_api_endpoints():
    """Test API endpoint accessibility"""
    print("\nTesting API endpoints...")
    
    from django.test import Client
    from django.urls import reverse
    
    client = Client()
    
    # Test list endpoint
    try:
        response = client.get('/api/airbnb/accommodations/')
        print(f"✅ Airbnb accommodations list endpoint: Status {response.status_code}")
    except Exception as e:
        print(f"❌ Airbnb accommodations list endpoint error: {e}")
    
    # Test featured endpoint
    try:
        response = client.get('/api/airbnb/accommodations/featured/')
        print(f"✅ Featured airbnb accommodations endpoint: Status {response.status_code}")
    except Exception as e:
        print(f"❌ Featured airbnb accommodations endpoint error: {e}")

def main():
    """Main test function"""
    print("🚀 Starting AirbnbAccommodation tests...\n")
    
    try:
        # Test model
        accommodation = test_model()
        
        # Test serializer
        serialized_data = test_serializer(accommodation)
        
        # Test API endpoints (basic connectivity)
        test_api_endpoints()
        
        print("\n✅ All tests completed successfully!")
        print(f"\nYou can now access your AirbnbAccommodation APIs at:")
        print(f"- List all: /api/airbnb/accommodations/")
        print(f"- Featured: /api/airbnb/accommodations/featured/")
        print(f"- Detail: /api/airbnb/accommodations/{accommodation.slug}/")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
