import re

# Read the current serializers.py file
with open('/opt/project/tours/backend/tourism/serializers.py', 'r') as f:
    content = f.read()

# Find the import section and add the car hire models
import_pattern = r'(TourGuideProfile, TourService, TourTestimonial, TourOffer,\n    AboutPage)\n\)'
replacement = r'''\1,
    # Car Hire models
    CarHireBanner, CarHireCompany, CarHireLocation, CarHireOffer, CarHireService, CarHireStats
)'''

new_content = re.sub(import_pattern, replacement, content)

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/serializers.py', 'w') as f:
    f.write(new_content)

print("Updated serializers.py imports successfully")
