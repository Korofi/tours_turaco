import re

# Read the current views.py file
with open('/opt/project/tours/backend/tourism/views.py', 'r') as f:
    content = f.read()

# Add car hire models to model imports
model_pattern = r'(Airline, FlightDestination, FlightOffer, FlightBanner, FlightService, FlightStats,)\n\)'
model_replacement = r'''\1
    # Car Hire models
    CarHireBanner, CarHireCompany, CarHireLocation, CarHireOffer, CarHireService, CarHireStats,
)'''

content = re.sub(model_pattern, model_replacement, content)

# Add car hire serializers to serializer imports - need to find the end of serializer imports
# First, let's find where the serializer imports end
serializer_imports_pattern = r'(from \.serializers import \([^)]+)\)'
match = re.search(serializer_imports_pattern, content, re.DOTALL)
if match:
    # Add car hire serializers to the import
    old_import = match.group(0)
    new_import = old_import.rstrip(')') + ',\n    # Car Hire serializers\n    CarHireBannerSerializer, CarHireCompanySerializer, CarHireLocationSerializer,\n    CarHireOfferSerializer, CarHireServiceSerializer, CarHireStatsSerializer,\n)'
    content = content.replace(old_import, new_import)

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/views.py', 'w') as f:
    f.write(content)

print("Updated views.py imports successfully")
