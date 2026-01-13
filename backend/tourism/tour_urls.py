"""
URL configuration for Tour API endpoints for the home-tour page.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import tour_views

# Create router and register viewsets
router = DefaultRouter()
router.register(r'hero-slides', tour_views.TourHeroSlideViewSet, basename='tour-hero-slides')
router.register(r'destinations', tour_views.TourDestinationViewSet, basename='tour-destinations')
router.register(r'categories', tour_views.TourCategoryViewSet, basename='tour-categories')
router.register(r'gallery', tour_views.TourGalleryViewSet, basename='tour-gallery')
router.register(r'guides', tour_views.TourGuideProfileViewSet, basename='tour-guides')
router.register(r'services', tour_views.TourServiceViewSet, basename='tour-services')
router.register(r'testimonials', tour_views.TourTestimonialViewSet, basename='tour-testimonials')
router.register(r'offers', tour_views.TourOfferViewSet, basename='tour-offers')

app_name = 'tour'

urlpatterns = [
    # ViewSet URLs
    path('', include(router.urls)),
    
    # Single endpoints
    path('about/', tour_views.TourAboutSectionView.as_view(), name='about-section'),
    path('page-data/', tour_views.TourPageDataView.as_view(), name='page-data'),
    path('search/', tour_views.TourSearchView.as_view(), name='search'),
    
    # Custom endpoint aliases for easier frontend consumption
    path('hero/', tour_views.TourHeroSlideViewSet.as_view({'get': 'active_slides'}), name='hero-slides-active'),
    path('destinations/featured/', tour_views.TourDestinationViewSet.as_view({'get': 'featured'}), name='destinations-featured'),
    path('destinations/popular/', tour_views.TourDestinationViewSet.as_view({'get': 'popular'}), name='destinations-popular'),
    path('categories/with-tours/', tour_views.TourCategoryViewSet.as_view({'get': 'with_tours'}), name='categories-with-tours'),
    path('gallery/featured/', tour_views.TourGalleryViewSet.as_view({'get': 'featured'}), name='gallery-featured'),
    path('gallery/by-destination/', tour_views.TourGalleryViewSet.as_view({'get': 'by_destination'}), name='gallery-by-destination'),
    path('guides/featured/', tour_views.TourGuideProfileViewSet.as_view({'get': 'featured'}), name='guides-featured'),
    path('guides/by-experience/', tour_views.TourGuideProfileViewSet.as_view({'get': 'by_experience'}), name='guides-by-experience'),
    path('services/by-price/', tour_views.TourServiceViewSet.as_view({'get': 'by_price_range'}), name='services-by-price'),
    path('testimonials/featured/', tour_views.TourTestimonialViewSet.as_view({'get': 'featured'}), name='testimonials-featured'),
    path('testimonials/high-rated/', tour_views.TourTestimonialViewSet.as_view({'get': 'high_rated'}), name='testimonials-high-rated'),
    path('testimonials/recent/', tour_views.TourTestimonialViewSet.as_view({'get': 'recent'}), name='testimonials-recent'),
    
    # Tour offers custom endpoints
    path('offers/featured/', tour_views.TourOfferViewSet.as_view({'get': 'featured'}), name='offers-featured'),
    path('offers/active/', tour_views.TourOfferViewSet.as_view({'get': 'active'}), name='offers-active'),
    path('offers/expiring-soon/', tour_views.TourOfferViewSet.as_view({'get': 'expiring_soon'}), name='offers-expiring-soon'),
    path('offers/by-discount/', tour_views.TourOfferViewSet.as_view({'get': 'by_discount'}), name='offers-by-discount'),
    path('offers/by-destination/', tour_views.TourOfferViewSet.as_view({'get': 'by_destination'}), name='offers-by-destination'),
    path('offers/by-tour/', tour_views.TourOfferViewSet.as_view({'get': 'by_tour'}), name='offers-by-tour'),
]
