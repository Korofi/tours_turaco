import os
import sys
import django

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourism_backend.settings')
django.setup()

from tourism.models import CarCategory, CarFeature, CarRentalLocation, CarRentalCompany, CarHire
from datetime import datetime, timedelta

def test_car_hire_models():
    print("Testing Car Hire Models...")

    try:
        # Create a car category
        car_category, created = CarCategory.objects.get_or_create(
            name="Economy",
            defaults={
                'car_size': "economy", 
                'description': "Affordable and fuel-efficient cars",
                'typical_models': "Toyota Corolla or similar",
                'passenger_capacity': 4,
                'luggage_capacity': 2,
                'base_price_per_day': 29.99,
                'main_image': "test.jpg"
            }
        )
        print(f"Car category: {car_category} ({'created' if created else 'exists'})")

        # Create a car feature
        car_feature, created = CarFeature.objects.get_or_create(
            name="GPS Navigation",
            defaults={
                'feature_type': "optional",
                'description': "Satellite navigation system",
                'price_per_day': 5.99
            }
        )
        print(f"Car feature: {car_feature} ({'created' if created else 'exists'})")

        # Create a rental location
        rental_location, created = CarRentalLocation.objects.get_or_create(
            name="Downtown Airport",
            defaults={
                'location_type': "airport",
                'city': "New York",
                'country': "USA",
                'address': "123 Airport Blvd",
                'airport_code': "JFK"
            }
        )
        print(f"Rental location: {rental_location} ({'created' if created else 'exists'})")

        # Create a rental company
        rental_company, created = CarRentalCompany.objects.get_or_create(
            name="Budget Cars",
            defaults={
                'description': "Affordable car rentals worldwide",
                'rating': 4.2,
                'minimum_age': 21
            }
        )
        if created:
            rental_company.locations.add(rental_location)
        print(f"Rental company: {rental_company} ({'created' if created else 'exists'})")

        # Create a car hire offer
        car_hire, created = CarHire.objects.get_or_create(
            make_model="Toyota Corolla 2023",
            rental_company=rental_company,
            defaults={
                'car_category': car_category,
                'pickup_location': rental_location,
                'dropoff_location': rental_location,
                'base_price_per_day': 29.99,
                'available_from': datetime.now(),
                'available_until': datetime.now() + timedelta(days=365),
                'rating': 4.1
            }
        )
        if created:
            car_hire.features.add(car_feature)
        print(f"Car hire: {car_hire} ({'created' if created else 'exists'})")

        print("\n=== DATABASE COUNTS ===")
        print(f"Total categories: {CarCategory.objects.count()}")
        print(f"Total features: {CarFeature.objects.count()}")  
        print(f"Total locations: {CarRentalLocation.objects.count()}")
        print(f"Total companies: {CarRentalCompany.objects.count()}")
        print(f"Total car hires: {CarHire.objects.count()}")

        print("\n=== TESTING SERIALIZERS ===")
        from tourism.serializers import CarCategorySerializer, CarHireListSerializer
        
        # Test car category serializer
        category_serializer = CarCategorySerializer(car_category)
        print("Car Category Serialized:")
        print(category_serializer.data)
        
        # Test car hire serializer  
        car_hire_serializer = CarHireListSerializer(car_hire, context={'rental_days': 3})
        print("\nCar Hire Serialized:")
        print(car_hire_serializer.data)

        print("\n✅ All tests completed successfully!")
        return True

    except Exception as e:
        print(f"❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_car_hire_models()
    sys.exit(0 if success else 1)
