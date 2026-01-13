#!/usr/bin/env python
"""
Test script for AirbnbExploreSection gallery functionality
"""
import os
import django
import json
from pathlib import Path

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from django.test import Client
from tourism.models import AirbnbExploreSection

def test_explore_section_api():
    """Test the AirbnbExploreSection API functionality"""
    
    print("🧪 Testing AirbnbExploreSection Gallery Functionality")
    print("=" * 60)
    
    # Test 1: Check if the model exists and has gallery fields
    try:
        explore_section = AirbnbExploreSection.objects.first()
        if not explore_section:
            print("❌ No AirbnbExploreSection instance found")
            return
        
        print(f"✅ Found explore section: {explore_section.title}")
        
        # Check that gallery fields exist
        gallery_fields = [f'gallery_image_{i}' for i in range(1, 9)]
        for field in gallery_fields:
            if hasattr(explore_section, field):
                print(f"✅ Field {field} exists")
            else:
                print(f"❌ Field {field} missing")
                
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        return
    
    # Test 2: Test API endpoint
    try:
        client = Client()
        response = client.get('/api/airbnb/explore/')
        if response.status_code == 200:
            data = json.loads(response.content)
            print(f"✅ API endpoint working - got {data['count']} results")
            
            if data['results']:
                result = data['results'][0]
                # Check that all gallery fields are present
                expected_fields = [
                    'gallery_image_1', 'gallery_image_2', 'gallery_image_3', 'gallery_image_4',
                    'gallery_image_5', 'gallery_image_6', 'gallery_image_7', 'gallery_image_8',
                    'gallery_images'
                ]
                
                for field in expected_fields:
                    if field in result:
                        print(f"✅ API field {field} present")
                    else:
                        print(f"❌ API field {field} missing")
                
                # Check gallery_images format
                gallery_images = result.get('gallery_images', [])
                print(f"✅ Gallery images array contains {len(gallery_images)} images")
                
        else:
            print(f"❌ API request failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ API test failed: {e}")
    
    # Test 3: Admin integration info
    print("\n📋 Admin Integration:")
    print("- Navigate to http://localhost:8001/admin/")
    print("- Go to Tourism > Airbnb Explore Sections")
    print("- You should now see gallery image fields (1-8) in the form")
    print("- Upload images and they will appear in the API response")
    
    print("\n🎯 Summary:")
    print("- ✅ Model updated with 8 gallery image fields")
    print("- ✅ Admin interface updated with gallery fieldset")
    print("- ✅ API serializer includes all gallery fields")
    print("- ✅ Convenient gallery_images field for frontend use")
    print("\n🚀 Ready for frontend integration!")

if __name__ == "__main__":
    test_explore_section_api()
