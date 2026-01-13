from django.urls import path
from . import bnb_views

urlpatterns = [
    # BnB Air API endpoints (Enhanced BnB functionality matching frontend)
    path('properties/', bnb_views.BnBAccommodationListView.as_view(), name='bnb-properties'),
    path('properties/<slug:slug>/', bnb_views.BnBAccommodationDetailView.as_view(), name='bnb-property-detail'),
    path('accommodation-types/', bnb_views.AccommodationTypeListView.as_view(), name='bnb-property-types'),
    path('amenities/', bnb_views.AmenityListView.as_view(), name='bnb-amenities'),
    path('bookings/', bnb_views.BnBBookingCreateView.as_view(), name='bnb-booking-create'),
    path('search-suggestions/', bnb_views.bnb_search_suggestions, name='bnb-search-suggestions'),
    path('properties/<int:accommodation_id>/availability/', bnb_views.bnb_accommodation_availability, name='bnb-property-availability'),
    path('properties/<int:accommodation_id>/reviews/', bnb_views.bnb_accommodation_review_create, name='bnb-property-review-create'),
    path('stats/', bnb_views.bnb_accommodation_stats, name='bnb-property-stats'),
    path('featured/', bnb_views.bnb_featured_accommodations, name='bnb-featured-properties'),
]
