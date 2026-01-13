from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    # Tour Type endpoints
    path('tour-types/', views.TourTypeListView.as_view(), name='tour-types'),
    path('tour-types/<slug:slug>/', views.TourTypeDetailView.as_view(), name='tour-type-detail'),
    
    # Core tourism endpoints that frontend expects
    path('categories/', views.CategoryListView.as_view(), name='categories'),
    path('categories/<slug:slug>/', views.CategoryDetailView.as_view(), name='category-detail'),
    path('destinations/', views.DestinationListView.as_view(), name='destinations'),
    path('destinations/featured/', views.FeaturedDestinationsView.as_view(), name='featured-destinations'),
    path('destinations/<slug:slug>/', views.DestinationDetailView.as_view(), name='destination-detail'),
    path('tours/', views.TourListView.as_view(), name='tours'),
    path('tours/featured/', views.FeaturedToursView.as_view(), name='featured-tours'),
    path('tours/<slug:slug>/', views.TourDetailView.as_view(), name='tour-detail'),
    path('hero-slides/', views.HeroSlideView.as_view(), name='hero-slides'),
    path('about-section/', views.AboutSectionView.as_view(), name='about-section'),
    path('gallery/', views.GalleryListView.as_view(), name='gallery'),
    path('gallery/featured/', views.FeaturedGalleryView.as_view(), name='featured-gallery'),
    path('social-media/posts/featured/', views.FeaturedSocialMediaPostsView.as_view(), name='featured-social-media-posts'),
    path('accommodation-locations/', views.AccommodationLocationListView.as_view(), name='accommodation-locations'),
    path('navigation/', views.NavigationListView.as_view(), name='navigation'),
    path("about-page/", views.AboutPageView.as_view(), name="about-page"),
    path("testimonials/", views.TestimonialListView.as_view(), name="testimonials"),
    # Additional endpoints for frontend compatibility  
    path('social-media-links/', views.SocialMediaLinkListView.as_view(), name='social-media-links-alt'),
    path('social-media-posts/', views.SocialMediaPostListView.as_view(), name='social-media-posts-alt'),
    path('social-media-posts/featured/', views.FeaturedSocialMediaPostsView.as_view(), name='featured-social-media-posts-alt'),
    
    # path('about/', views.AboutPageView.as_view(), name='about'),
    # path('counter/', views.CounterListView.as_view(), name='counter'),
    path('brands/', views.BrandLogoListView.as_view(), name='brands'),
    path('social-media/links/', views.SocialMediaLinkListView.as_view(), name='social-media-links'),
    path('social-media/posts/', views.SocialMediaPostListView.as_view(), name='social-media-posts'),
    path('locations/', views.AccommodationLocationListView.as_view(), name='locations'),
    path('service-types/', views.ServiceTypeListView.as_view(), name='service-types'),
    path("services/", views.ServiceListView.as_view(), name="services"),
    path("services/featured/", views.FeaturedServicesView.as_view(), name="featured-services"),
    path("services/<slug:slug>/", views.ServiceDetailView.as_view(), name="service-detail"),
    path('car-types/', views.CarTypeListView.as_view(), name='car-types'),
    path('package-types/', views.PackageTypeListView.as_view(), name='package-types'),
    path('accommodation-types/', views.AccommodationTypeListView.as_view(), name='accommodation-types'),
    path('amenities/', views.AmenityListView.as_view(), name='amenities'),
    path('accommodations/', views.AccommodationListView.as_view(), name='accommodations'),
    path('accommodations/featured/', views.FeaturedAccommodationListView.as_view(), name='accommodations-featured'),
    path('accommodations/<slug:slug>/', views.AccommodationDetailView.as_view(), name='accommodation-detail'),
    
    # Airbnb template endpoints
    path('airbnb/hero-slides/', views.AirbnbHeroSlideListView.as_view(), name='airbnb-hero-slides'),
    path('airbnb/about/', views.AirbnbAboutSectionView.as_view(), name='airbnb-about-section'),
    path('airbnb/property-section/', views.AirbnbPropertySectionView.as_view(), name='airbnb-property-section'),
    path('airbnb/explore-section/', views.AirbnbExploreSectionView.as_view(), name='airbnb-explore-section'),
    path('airbnb/team-section/', views.AirbnbTeamSectionView.as_view(), name='airbnb-team-section'),
    path('airbnb/team-members/', views.AirbnbTeamMemberListView.as_view(), name='airbnb-team-members'),
    path('airbnb/testimonial-section/', views.AirbnbTestimonialSectionView.as_view(), name='airbnb-testimonial-section'),
    path('airbnb/testimonials/', views.AirbnbTestimonialListView.as_view(), name='airbnb-testimonials'),
    path('airbnb/contact-section/', views.AirbnbContactSectionView.as_view(), name='airbnb-contact-section'),
    path('airbnb/blog-section/', views.AirbnbBlogSectionView.as_view(), name='airbnb-blog-section'),
    path('airbnb/blog-posts/', views.AirbnbBlogPostListView.as_view(), name='airbnb-blog-posts'),
    path('airbnb/properties/', views.AirbnbAccommodationListView.as_view(), name='airbnb-properties'),
    path('airbnb/properties/<slug:slug>/', views.AirbnbAccommodationDetailView.as_view(), name='airbnb-property-detail'),
    
    # Air Tickets template endpoints
    path('airticket/hero-slides/', views.AirTicketHeroSlideListView.as_view(), name='airticket-hero-slides'),
    path('airticket/sub-hero-slides/', views.AirTicketSubHeroSlideListView.as_view(), name='airticket-sub-hero-slides'),
    path('airticket/destinations/', views.AirTicketDestinationListView.as_view(), name='airticket-destinations'),
    path('airticket/destinations/featured/', views.FeaturedAirTicketDestinationsView.as_view(), name='featured-airticket-destinations'),
    path('airticket/destinations/<slug:slug>/', views.AirTicketDestinationDetailView.as_view(), name='airticket-destination-detail'),
    path('airticket/categories/', views.AirTicketCategoryListView.as_view(), name='airticket-categories'),
    path('airticket/about/', views.AirTicketAboutSectionView.as_view(), name='airticket-about-section'),
    path('airticket/tour-section/', views.AirTicketTourSectionView.as_view(), name='airticket-tour-section'),
    path('airticket/tours/', views.AirTicketTourListView.as_view(), name='airticket-tours'),
    path('airticket/tours/featured/', views.FeaturedAirTicketToursView.as_view(), name='featured-airticket-tours'),
    path('airticket/tours/<slug:slug>/', views.AirTicketTourDetailView.as_view(), name='airticket-tour-detail'),
    path('airticket/gallery/', views.AirTicketGalleryListView.as_view(), name='airticket-gallery'),
    path('airticket/agents/', views.AirTicketAgentListView.as_view(), name='airticket-agents'),
    path('airticket/services/', views.AirTicketServiceListView.as_view(), name='airticket-services'),
    path('airticket/contact/', views.AirTicketContactSectionView.as_view(), name='airticket-contact-section'),
    path('airticket/testimonials/', views.AirTicketTestimonialListView.as_view(), name='airticket-testimonials'),
    path('airticket/testimonials/featured/', views.FeaturedAirTicketTestimonialsView.as_view(), name='featured-airticket-testimonials'),
    path('airticket/brands/', views.AirTicketBrandListView.as_view(), name='airticket-brands'),
    path('airticket/blog/', views.AirTicketBlogPostListView.as_view(), name='airticket-blog-posts'),
    path('airticket/blog/featured/', views.FeaturedAirTicketBlogPostsView.as_view(), name='featured-airticket-blog-posts'),
    path('airticket/blog/<slug:slug>/', views.AirTicketBlogPostDetailView.as_view(), name='airticket-blog-post-detail'),
    
    # Flight API endpoints (for home-ticket page)
    path('flight-page/', views.FlightPageView.as_view(), name='flight-page'),
    path('flight-offers/', views.FlightOfferListView.as_view(), name='flight-offers'),
    path('flight-destinations/', views.FlightDestinationListView.as_view(), name='flight-destinations'),
    path('flight-services/', views.FlightServiceListView.as_view(), name='flight-services'),
    path('flight-stats/', views.FlightStatsListView.as_view(), name='flight-stats'),
    path('airlines/', views.AirlineListView.as_view(), name='airlines'),

    # Tour API endpoints (for home-tour page)
    path('tour/', include('tourism.tour_urls')),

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

    # Hotel Banner Endpoints
    path("hotel/banner/", views.HotelBannerListView.as_view(), name="hotel-banner"),
    path("hotel/services/", views.HotelServiceListView.as_view(), name="hotel-services"),
    path("hotel/services/featured/", views.HotelServiceFeaturedListView.as_view(), name="hotel-services-featured"),
    path("hotel/stats/", views.HotelStatsListView.as_view(), name="hotel-stats"),
    path("hotel/page-data/", views.HotelPageView.as_view(), name="hotel-page-data"),


#    # New Car Hire API Endpoints (Skyscanner-like functionality)
#    
#    # Car Categories
##    path("car-hire/categories/", views.CarCategoryListView.as_view(), name="car-categories"),
#    path("car-hire/categories/<slug:slug>/", views.CarCategoryDetailView.as_view(), name="car-category-detail"),
#    
#    # Car Features
##    path("car-hire/features/", views.CarFeatureListView.as_view(), name="car-features"),
#    
#    # Rental Locations
##    path("car-hire/rental-locations/", views.CarRentalLocationListView.as_view(), name="car-rental-locations"),
##    path("car-hire/rental-locations/<slug:slug>/", views.CarRentalLocationDetailView.as_view(), name="car-rental-location-detail"),
#    
#    # Rental Companies
##    path("car-hire/rental-companies/", views.CarRentalCompanyListView.as_view(), name="car-rental-companies"),
##    path("car-hire/rental-companies/<slug:slug>/", views.CarRentalCompanyDetailView.as_view(), name="car-rental-company-detail"),
#    
#    # Car Hire Search and Listings
#    path("car-hire/search/", views.CarHireSearchView.as_view(), name="car-hire-search"),
#    path("car-hire/cars/", views.CarHireListView.as_view(), name="car-hire-list"),
#    path("car-hire/cars/<int:pk>/", views.CarHireDetailView.as_view(), name="car-hire-detail"),
#    
#    # Bookings
#    path("car-hire/bookings/", views.CarHireBookingListCreateView.as_view(), name="car-hire-bookings"),
#    path("car-hire/bookings/<str:booking_reference>/", views.CarHireBookingDetailView.as_view(), name="car-hire-booking-detail"),
#    
#    # Reviews
#    path("car-hire/reviews/", views.CarHireReviewListCreateView.as_view(), name="car-hire-reviews"),
#    path("car-hire/reviews/<int:pk>/", views.CarHireReviewDetailView.as_view(), name="car-hire-review-detail"),
#    
#    # Page Content
#    path("car-hire/hero-slides/", views.CarHireHeroSlideListView.as_view(), name="car-hire-hero-slides"),
#    path("car-hire/about/", views.CarHireAboutSectionView.as_view(), name="car-hire-about"),
#    
#    # Utility Endpoints
#    path("car-hire/statistics/", views.car_hire_statistics, name="car-hire-statistics"),
#    
#    # BnB Air Module - Complete BnB functionality
#    #path('bnbair/', include('tourism.bnb_urls')),
]

