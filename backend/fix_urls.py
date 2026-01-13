import re

# Read the current urls.py file
with open('/opt/project/tours/backend/tourism/urls.py', 'r') as f:
    content = f.read()

# Find the last URL pattern and the car hire section
car_hire_pattern = r'(\s+path\(\'tour/\', include\(\'tourism\.tour_urls\'\)\),\n\])'
car_hire_urls = '''    path('tour/', include('tourism.tour_urls')),

    # Car Hire API endpoints (for home-carhire page)
    path('car-hire/banners/', views.CarHireBannerListView.as_view(), name='car-hire-banners'),
    path('car-hire/companies/', views.CarHireCompanyListView.as_view(), name='car-hire-companies'),
    path('car-hire/locations/', views.CarHireLocationListView.as_view(), name='car-hire-locations'),
    path('car-hire/locations/featured/', views.FeaturedCarHireLocationsView.as_view(), name='featured-car-hire-locations'),
    path('car-hire/offers/', views.CarHireOfferListView.as_view(), name='car-hire-offers'),
    path('car-hire/offers/featured/', views.FeaturedCarHireOffersView.as_view(), name='featured-car-hire-offers'),
    path('car-hire/offers/<int:pk>/', views.CarHireOfferDetailView.as_view(), name='car-hire-offer-detail'),
    path('car-hire/services/', views.CarHireServiceListView.as_view(), name='car-hire-services'),
    path('car-hire/stats/', views.CarHireStatsListView.as_view(), name='car-hire-stats'),
]'''

new_content = re.sub(car_hire_pattern, car_hire_urls, content)

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/urls.py', 'w') as f:
    f.write(new_content)

print("Updated urls.py successfully")
