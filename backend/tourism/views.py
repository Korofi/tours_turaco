from rest_framework import generics
from rest_framework.generics import (
    ListAPIView, RetrieveAPIView, CreateAPIView, ListCreateAPIView,
    RetrieveUpdateAPIView, RetrieveUpdateDestroyAPIView,
)
from rest_framework import filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.utils import timezone
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework import filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.utils import timezone
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.utils import timezone
from .models import (
    AboutPage, TourType, Category, Destination, Tour, Activity, Resort, TourGuide, 
    Service, ShopItem, Blog, Gallery, Pricing, FAQ, Contact, Review, Testimonial, BrandLogo, AboutSection, HeroSlide,
    SocialMediaLink, SocialMediaPost, ServiceType, AccommodationLocation, CarType, PackageType, Navigation,
    AccommodationType, Amenity, Accommodation, AccommodationImage, AccommodationBooking,
    AirbnbHeroSlide, AirbnbAboutSection, AirbnbPropertySection, AirbnbExploreSection,
    AirbnbTeamSection, AirbnbTeamMember, AirbnbTestimonialSection, AirbnbContactSection, AirbnbTestimonial, AirbnbBlogSection, AirbnbBlogPost, AirbnbAccommodation,
    # AirTicket models
    AirTicketHeroSlide, AirTicketSubHeroSlide, AirTicketDestination, AirTicketCategory, AirTicketAboutSection,
    AirTicketTourSection, AirTicketTour, AirTicketGallery, AirTicketAgent, AirTicketService, AirTicketContact,
    AirTicketTestimonial, AirTicketBrand, AirTicketBlogPost,
    # Flight models
    Airline, FlightDestination, FlightOffer, FlightBanner, FlightService, FlightStats,
    # Car Hire models
    CarHireBanner, CarHireCompany, CarHireLocation, CarHireOffer, CarHireService, CarHireStats,
    # Hotel Banner models
    HotelBanner, HotelService, HotelStats,
)
from .serializers import (
    AboutPageSerializer,
    TourTypeSerializer, CategorySerializer, DestinationSerializer, DestinationListSerializer,
    TourSerializer, TourListSerializer, ActivitySerializer, ActivityListSerializer,
    ResortSerializer, ResortListSerializer, TourGuideSerializer, TourGuideListSerializer,
    ServiceSerializer, ServiceListSerializer, ShopItemSerializer, ShopItemListSerializer,
    BlogSerializer, BlogListSerializer, GallerySerializer, PricingSerializer,
    FAQSerializer, ContactSerializer, ReviewSerializer, TestimonialSerializer,
    BrandLogoSerializer, AboutSectionSerializer, HeroSlideSerializer,
    SocialMediaLinkSerializer, SocialMediaPostSerializer, ServiceTypeSerializer,
    AccommodationLocationSerializer, CarTypeSerializer, PackageTypeSerializer,
    NavigationSerializer, AccommodationTypeSerializer, AmenitySerializer,
    AccommodationListSerializer, AccommodationSerializer, AccommodationBookingSerializer,
    AirbnbHeroSlideSerializer, AirbnbAboutSectionSerializer, AirbnbPropertySectionSerializer,
    AirbnbExploreSectionSerializer, AirbnbTeamSectionSerializer, AirbnbTeamMemberSerializer,
    AirbnbTestimonialSectionSerializer, AirbnbContactSectionSerializer,
    AirbnbTestimonialSerializer, AirbnbBlogSectionSerializer, AirbnbBlogPostSerializer,
    AirbnbBlogPostListSerializer, AirbnbAccommodationSerializer,
    # AirTicket serializers
    AirTicketHeroSlideSerializer, AirTicketSubHeroSlideSerializer, AirTicketDestinationSerializer, AirTicketCategorySerializer,
    AirTicketAboutSectionSerializer, AirTicketTourSectionSerializer, AirTicketTourSerializer, AirTicketGallerySerializer,
    AirTicketAgentSerializer, AirTicketServiceSerializer, AirTicketContactSerializer,
    AirTicketTestimonialSerializer, AirTicketBrandSerializer, AirTicketBlogPostSerializer,
    # Flight serializers
    AirlineSerializer, FlightDestinationSerializer, FlightOfferSerializer,
    FlightBannerSerializer, FlightServiceSerializer, FlightStatsSerializer,
    AirTicketBlogPostListSerializer
,
    # Car Hire serializers
    CarHireBannerSerializer, CarHireCompanySerializer, CarHireLocationSerializer,
    CarHireOfferSerializer, CarHireServiceSerializer, CarHireStatsSerializer,
    # Hotel Banner serializers
    HotelBannerSerializer, HotelServiceSerializer, HotelStatsSerializer, HotelPageDataSerializer,
)
# Category Views
class CategoryListView(ListAPIView):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']


class CategoryDetailView(RetrieveAPIView):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    lookup_field = 'slug'


# Destination Views


class TourTypeListView(generics.ListAPIView):
    """List all tour types"""
    queryset = TourType.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = TourTypeSerializer
    pagination_class = None  # Don't paginate tour types

class TourTypeDetailView(generics.RetrieveAPIView):
    """Get a specific tour type"""
    queryset = TourType.objects.filter(is_active=True)
    serializer_class = TourTypeSerializer
    lookup_field = 'slug'


class DestinationListView(ListAPIView):
    queryset = Destination.objects.filter(is_active=True)
    serializer_class = DestinationListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'country', 'difficulty', 'featured']
    search_fields = ['name', 'description', 'country', 'city']
    ordering_fields = ['name', 'price', 'rating', 'created_at']
    ordering = ['-featured', '-created_at']


class DestinationDetailView(RetrieveAPIView):
    queryset = Destination.objects.filter(is_active=True)
    serializer_class = DestinationSerializer
    lookup_field = 'slug'


class FeaturedDestinationsView(ListAPIView):
    queryset = Destination.objects.filter(is_active=True, featured=True)
    serializer_class = DestinationListSerializer


# Tour Views
class TourListView(ListAPIView):
    queryset = Tour.objects.filter(is_active=True)
    serializer_class = TourListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tour_type', 'difficulty_level', 'featured']
    search_fields = ['name', 'description', 'departure_location']
    ordering_fields = ['name', 'price', 'duration_days', 'rating', 'created_at']
    ordering = ['-featured', '-created_at']


class TourDetailView(RetrieveAPIView):
    queryset = Tour.objects.filter(is_active=True)
    serializer_class = TourSerializer
    lookup_field = 'slug'


class FeaturedToursView(ListAPIView):
    queryset = Tour.objects.filter(is_active=True, featured=True)
    serializer_class = TourListSerializer


# Activity Views
class ActivityListView(ListAPIView):
    queryset = Activity.objects.filter(is_active=True)
    serializer_class = ActivityListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['activity_type', 'difficulty_level', 'featured']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'duration_hours', 'rating', 'created_at']
    ordering = ['-featured', '-created_at']


class ActivityDetailView(RetrieveAPIView):
    queryset = Activity.objects.filter(is_active=True)
    serializer_class = ActivitySerializer
    lookup_field = 'slug'


class FeaturedActivitiesView(ListAPIView):
    queryset = Activity.objects.filter(is_active=True, featured=True)
    serializer_class = ActivityListSerializer


# Resort Views
class ResortListView(ListAPIView):
    queryset = Resort.objects.filter(is_active=True)
    serializer_class = ResortListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['destination', 'star_rating', 'featured']
    search_fields = ['name', 'description', 'address']
    ordering_fields = ['name', 'price_per_night', 'star_rating', 'rating', 'created_at']
    ordering = ['-featured', '-star_rating', '-created_at']


class ResortDetailView(RetrieveAPIView):
    queryset = Resort.objects.filter(is_active=True)
    serializer_class = ResortSerializer
    lookup_field = 'slug'


class FeaturedResortsView(ListAPIView):
    queryset = Resort.objects.filter(is_active=True, featured=True)
    serializer_class = ResortListSerializer


# Tour Guide Views
class TourGuideListView(ListAPIView):
    queryset = TourGuide.objects.filter(is_active=True)
    serializer_class = TourGuideListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['experience_years']
    search_fields = ['first_name', 'last_name', 'bio']
    ordering_fields = ['experience_years', 'hourly_rate', 'daily_rate', 'rating', 'created_at']
    ordering = ['-rating', '-created_at']


class TourGuideDetailView(RetrieveAPIView):
    queryset = TourGuide.objects.filter(is_active=True)
    serializer_class = TourGuideSerializer
    lookup_field = 'slug'


# Service Views
class ServiceListView(ListAPIView):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['service_type', 'featured']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'rating', 'created_at']
    ordering = ['-featured', '-created_at']


class ServiceDetailView(RetrieveAPIView):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    lookup_field = 'slug'


class FeaturedServicesView(ListAPIView):
    queryset = Service.objects.filter(is_active=True, featured=True)
    serializer_class = ServiceListSerializer


# Shop Views
class ShopItemListView(ListAPIView):
    queryset = ShopItem.objects.filter(is_active=True)
    serializer_class = ShopItemListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'item_type', 'featured']
    search_fields = ['name', 'description', 'sku']
    ordering_fields = ['name', 'price', 'rating', 'created_at']
    ordering = ['-featured', '-created_at']


class ShopItemDetailView(RetrieveAPIView):
    queryset = ShopItem.objects.filter(is_active=True)
    serializer_class = ShopItemSerializer
    lookup_field = 'slug'


class FeaturedShopItemsView(ListAPIView):
    queryset = ShopItem.objects.filter(is_active=True, featured=True)
    serializer_class = ShopItemListSerializer


# Blog Views
class BlogListView(ListAPIView):
    queryset = Blog.objects.filter(is_published=True)
    serializer_class = BlogListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'author', 'featured']
    search_fields = ['title', 'content', 'tags']
    ordering_fields = ['title', 'published_at', 'views_count']
    ordering = ['-featured', '-published_at']


class BlogDetailView(RetrieveAPIView):
    queryset = Blog.objects.filter(is_published=True)
    serializer_class = BlogSerializer
    lookup_field = 'slug'


class FeaturedBlogsView(ListAPIView):
    queryset = Blog.objects.filter(is_published=True, featured=True)
    serializer_class = BlogListSerializer


# Gallery Views
class GalleryListView(ListAPIView):
    queryset = Gallery.objects.filter(is_active=True)
    serializer_class = GallerySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'destination', 'featured']
    search_fields = ['title', 'description', 'photographer']
    ordering_fields = ['title', 'order', 'created_at']
    ordering = ['order', '-created_at']


class FeaturedGalleryView(ListAPIView):
    queryset = Gallery.objects.filter(is_active=True, featured=True)
    serializer_class = GallerySerializer


# Pricing Views
class PricingListView(ListAPIView):
    queryset = Pricing.objects.filter(is_active=True)
    serializer_class = PricingSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['plan_type', 'popular']
    ordering_fields = ['price', 'name']
    ordering = ['price']


# FAQ Views
class FAQListView(ListAPIView):
    queryset = FAQ.objects.filter(is_active=True)
    serializer_class = FAQSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category']
    search_fields = ['question', 'answer']
    ordering = ['order', 'question']


# Contact Views
class ContactCreateView(CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


# Review Views
class ReviewCreateView(CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class ReviewListView(ListAPIView):
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['content_type', 'object_id', 'rating', 'is_approved']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Review.objects.filter(is_approved=True)


class TestimonialListView(ListAPIView):
    """Get active testimonials for homepage"""
    serializer_class = TestimonialSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['featured', 'rating']
    ordering = ['-featured', 'order', '-created_at']
    
    def get_queryset(self):
        return Testimonial.objects.filter(is_active=True)


class BrandLogoListView(ListAPIView):
    """Get active brand logos for homepage"""
    queryset = BrandLogo.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = BrandLogoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'order', 'created_at']
    ordering = ['order', 'name']


# Social Media Views
class SocialMediaLinkListView(ListAPIView):
    """Get active social media links for footer and other sections"""
    queryset = SocialMediaLink.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = SocialMediaLinkSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['platform']
    search_fields = ['name', 'url']
    ordering_fields = ['name', 'order', 'created_at']
    ordering = ['order', 'name']


class SocialMediaPostListView(ListAPIView):
    """Get active social media posts for Instagram gallery and similar sections"""
    queryset = SocialMediaPost.objects.filter(is_active=True)
    serializer_class = SocialMediaPostSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['platform', 'is_featured']
    search_fields = ['title', 'post_url']
    ordering_fields = ['title', 'order', 'posted_date', 'created_at']
    ordering = ['-is_featured', 'order', '-posted_date']


class FeaturedSocialMediaPostsView(ListAPIView):
    """Get featured social media posts for homepage/footer"""
    queryset = SocialMediaPost.objects.filter(is_active=True, is_featured=True).order_by('order', '-posted_date')
    serializer_class = SocialMediaPostSerializer


# Search Views
@api_view(['GET'])
def search_all(request):
    """Global search across all content types"""
    query = request.GET.get('q', '')
    if not query:
        return Response({'results': []})
    
    results = {
        'destinations': DestinationListSerializer(
            Destination.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query) | 
                Q(country__icontains=query) | Q(city__icontains=query)
            ).filter(is_active=True)[:5], many=True
        ).data,
        'tours': TourListSerializer(
            Tour.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
            ).filter(is_active=True)[:5], many=True
        ).data,
        'activities': ActivityListSerializer(
            Activity.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
            ).filter(is_active=True)[:5], many=True
        ).data,
        'resorts': ResortListSerializer(
            Resort.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
            ).filter(is_active=True)[:5], many=True
        ).data,
        'blog': BlogListSerializer(
            Blog.objects.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            ).filter(is_published=True)[:5], many=True
        ).data,
    }
    
    return Response(results)


# Dashboard Stats View
@api_view(['GET'])
def dashboard_stats(request):
    """Get statistics for dashboard"""
    stats = {
        'total_destinations': Destination.objects.filter(is_active=True).count(),
        'total_tours': Tour.objects.filter(is_active=True).count(),
        'total_activities': Activity.objects.filter(is_active=True).count(),
        'total_resorts': Resort.objects.filter(is_active=True).count(),
        'total_tour_guides': TourGuide.objects.filter(is_active=True).count(),
        'total_services': Service.objects.filter(is_active=True).count(),
        'total_shop_items': ShopItem.objects.filter(is_active=True).count(),
        'total_blog_posts': Blog.objects.filter(is_published=True).count(),
        'featured_destinations': Destination.objects.filter(is_active=True, featured=True).count(),
        'featured_tours': Tour.objects.filter(is_active=True, featured=True).count(),
        'pending_contacts': Contact.objects.filter(is_read=False).count(),
        'pending_reviews': Review.objects.filter(is_approved=False).count(),
    }
    return Response(stats)


# About Section View
class AboutSectionView(ListAPIView):
    """Get active About Section content"""
    queryset = AboutSection.objects.filter(is_active=True)
    serializer_class = AboutSectionSerializer


# Hero Slides View
class HeroSlideView(ListAPIView):
    """Get active Hero Slides ordered by order field"""
    queryset = HeroSlide.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = HeroSlideSerializer


# Service Type Views
class ServiceTypeListView(ListAPIView):
    """Get active Service Types for booking form"""
    queryset = ServiceType.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = ServiceTypeSerializer


# Accommodation Location Views
class AccommodationLocationListView(ListAPIView):
    """Get active Accommodation Locations for booking form"""
    queryset = AccommodationLocation.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = AccommodationLocationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['destination']


# Car Type Views
class CarTypeListView(ListAPIView):
    """Get active Car Types for car rental booking form"""
    queryset = CarType.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = CarTypeSerializer


# Package Type Views
class PackageTypeListView(ListAPIView):
    """Get active Package Types for package booking form"""
    queryset = PackageType.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = PackageTypeSerializer


# Navigation Views
class NavigationListView(ListAPIView):
    """Get active Navigation menu items ordered by order field"""
    queryset = Navigation.objects.filter(is_active=True).order_by('order', 'title')
    serializer_class = NavigationSerializer


# Airbnb Related Views

# Accommodation Type Views
class AccommodationTypeListView(ListAPIView):
    """Get active Accommodation Types for Airbnb booking form"""
    queryset = AccommodationType.objects.filter(is_active=True).order_by('name')
    serializer_class = AccommodationTypeSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']


# Amenity Views
class AmenityListView(ListAPIView):
    """Get active Amenities for Airbnb booking form"""
    queryset = Amenity.objects.filter(is_active=True).order_by('category', 'order', 'name')
    serializer_class = AmenitySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category', 'is_premium']
    search_fields = ['name', 'description']


# Accommodation Views
class AccommodationListView(ListAPIView):
    """Get active Accommodations for Airbnb listings"""
    queryset = Accommodation.objects.filter(is_active=True)
    serializer_class = AccommodationListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['accommodation_type', 'destination', 'bedrooms', 'bathrooms', 'max_guests']
    search_fields = ['name', 'description', 'address', 'host_name']
    ordering_fields = ['name', 'price_per_night', 'rating', 'created_at']
    ordering = ['-rating', '-created_at']


class FeaturedAccommodationListView(ListAPIView):
    """Get featured accommodations"""
    queryset = Accommodation.objects.filter(is_active=True, featured=True).order_by("-rating", "-created_at")
    serializer_class = AccommodationListSerializer


class AccommodationDetailView(RetrieveAPIView):
    """Get detailed Accommodation information"""
    queryset = Accommodation.objects.filter(is_active=True)
    serializer_class = AccommodationSerializer
    lookup_field = 'slug'


class AccommodationSearchView(ListAPIView):
    """Search Accommodations with advanced filters for booking"""
    serializer_class = AccommodationListSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['accommodation_type', 'destination', 'bedrooms', 'bathrooms']
    ordering_fields = ['price_per_night', 'rating', 'created_at']
    ordering = ['price_per_night']
    
    def get_queryset(self):
        queryset = Accommodation.objects.filter(is_active=True)
        
        # Filter by guest capacity
        guests = self.request.query_params.get('guests')
        if guests:
            try:
                guests = int(guests)
                queryset = queryset.filter(max_guests__gte=guests)
            except ValueError:
                pass
        
        # Filter by price range
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        
        if min_price:
            try:
                queryset = queryset.filter(price_per_night__gte=float(min_price))
            except ValueError:
                pass
                
        if max_price:
            try:
                queryset = queryset.filter(price_per_night__lte=float(max_price))
            except ValueError:
                pass
        
        # Filter by amenities
        amenities = self.request.query_params.getlist('amenities')
        if amenities:
            for amenity_id in amenities:
                try:
                    queryset = queryset.filter(amenities__id=int(amenity_id))
                except ValueError:
                    continue
        
        return queryset.distinct()


# Accommodation Booking Views
class AccommodationBookingCreateView(CreateAPIView):
    """Create new Accommodation booking"""
    queryset = AccommodationBooking.objects.all()
    serializer_class = AccommodationBookingSerializer
    
    def perform_create(self, serializer):
        # The model's save method will handle all calculations
        serializer.save()


class AccommodationBookingListView(ListAPIView):
    """List Accommodation bookings (admin use)"""
    queryset = AccommodationBooking.objects.all().order_by('-created_at')
    serializer_class = AccommodationBookingSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'accommodation']
    search_fields = ['booking_reference', 'guest_name', 'guest_email']
    ordering_fields = ['created_at', 'check_in_date', 'total_amount']
    ordering = ['-created_at']


class AccommodationBookingDetailView(RetrieveAPIView):
    """Get detailed Accommodation booking information"""
    queryset = AccommodationBooking.objects.all()
    serializer_class = AccommodationBookingSerializer
    lookup_field = 'booking_reference'


# Featured Accommodation Views
class FeaturedAccommodationsView(ListAPIView):
    """Get featured accommodations for homepage"""
    serializer_class = AccommodationListSerializer
    
    def get_queryset(self):
        # Return top-rated available accommodations as "featured"
        return Accommodation.objects.filter(
            is_active=True,
            rating__gte=4.0
        ).order_by('-rating', '-created_at')[:6]


# Airbnb Page Specific Views
class AirbnbHeroSlideListView(ListAPIView):
    """Get active Airbnb hero slides ordered by order field"""
    queryset = AirbnbHeroSlide.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = AirbnbHeroSlideSerializer


class AirbnbAboutSectionView(ListAPIView):
    """Get active Airbnb about section content"""
    queryset = AirbnbAboutSection.objects.filter(is_active=True)
    serializer_class = AirbnbAboutSectionSerializer


class AirbnbPropertySectionView(ListAPIView):
    """Get active Airbnb property section content"""
    queryset = AirbnbPropertySection.objects.filter(is_active=True)
    serializer_class = AirbnbPropertySectionSerializer


class AirbnbExploreSectionView(ListAPIView):
    """Get active Airbnb explore section content"""
    queryset = AirbnbExploreSection.objects.filter(is_active=True)
    serializer_class = AirbnbExploreSectionSerializer


class AirbnbTeamSectionView(ListAPIView):
    """Get active Airbnb team section content"""
    queryset = AirbnbTeamSection.objects.filter(is_active=True)
    serializer_class = AirbnbTeamSectionSerializer


class AirbnbTeamMemberListView(ListAPIView):
    """Get active Airbnb team members"""
    queryset = AirbnbTeamMember.objects.filter(is_active=True).order_by('-featured', 'order', 'name')
    serializer_class = AirbnbTeamMemberSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'experience_years']
    search_fields = ['name', 'position', 'bio', 'specialties']
    ordering_fields = ['name', 'position', 'experience_years', 'order', 'created_at']
    ordering = ['-featured', 'order', 'name']


class AirbnbTeamMemberDetailView(RetrieveAPIView):
    """Get detailed Airbnb team member information"""
    queryset = AirbnbTeamMember.objects.filter(is_active=True)
    serializer_class = AirbnbTeamMemberSerializer
    lookup_field = 'pk'


class FeaturedAirbnbTeamMembersView(ListAPIView):
    """Get featured Airbnb team members only"""
    queryset = AirbnbTeamMember.objects.filter(is_active=True, featured=True).order_by('order', 'name')
    serializer_class = AirbnbTeamMemberSerializer


class AirbnbTestimonialSectionView(ListAPIView):
    """Get active Airbnb testimonial section content"""
    queryset = AirbnbTestimonialSection.objects.filter(is_active=True)
    serializer_class = AirbnbTestimonialSectionSerializer


class AirbnbContactSectionView(ListAPIView):
    """Get active Airbnb contact section content"""
    queryset = AirbnbContactSection.objects.filter(is_active=True)
    serializer_class = AirbnbContactSectionSerializer


class AirbnbTestimonialListView(ListAPIView):
    """Get active Airbnb testimonials"""
    queryset = AirbnbTestimonial.objects.filter(is_active=True).order_by('-featured', 'order', '-created_at')
    serializer_class = AirbnbTestimonialSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'rating']
    search_fields = ['reviewer_name', 'property_stayed', 'testimonial_text']
    ordering_fields = ['reviewer_name', 'rating', 'stay_date', 'created_at']
    ordering = ['-featured', 'order', '-created_at']


class FeaturedAirbnbTestimonialsView(ListAPIView):
    """Get featured Airbnb testimonials only"""
    queryset = AirbnbTestimonial.objects.filter(is_active=True, featured=True).order_by('order', '-created_at')
    serializer_class = AirbnbTestimonialSerializer


class AirbnbBlogSectionView(ListAPIView):
    """Get active Airbnb blog section content"""
    queryset = AirbnbBlogSection.objects.filter(is_active=True)
    serializer_class = AirbnbBlogSectionSerializer


class AirbnbBlogPostListView(ListAPIView):
    """Get published Airbnb blog posts"""
    queryset = AirbnbBlogPost.objects.filter(is_published=True).order_by('-featured', '-published_at')
    serializer_class = AirbnbBlogPostListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'featured', 'author']
    search_fields = ['title', 'excerpt', 'content', 'tags']
    ordering_fields = ['title', 'published_at', 'views_count']
    ordering = ['-featured', '-published_at']


class AirbnbBlogPostDetailView(RetrieveAPIView):
    """Get detailed Airbnb blog post information"""
    queryset = AirbnbBlogPost.objects.filter(is_published=True)
    serializer_class = AirbnbBlogPostSerializer
    lookup_field = 'slug'
    
    def retrieve(self, request, *args, **kwargs):
        """Increment views count when retrieving a blog post"""
        instance = self.get_object()
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        return super().retrieve(request, *args, **kwargs)


class FeaturedAirbnbBlogPostsView(ListAPIView):
    """Get featured Airbnb blog posts only"""
    queryset = AirbnbBlogPost.objects.filter(is_published=True, featured=True).order_by('-published_at')
    serializer_class = AirbnbBlogPostListSerializer


# Airbnb Accommodation Views (for home-yacht page)
class AirbnbAccommodationListView(ListAPIView):
    """Get active Airbnb accommodations for home-yacht page"""
    queryset = AirbnbAccommodation.objects.filter(is_active=True).order_by('-featured', '-rating', '-created_at')
    serializer_class = AirbnbAccommodationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['property_type', 'featured', 'bedrooms', 'max_guests']
    search_fields = ['name', 'description', 'host_name']
    ordering_fields = ['name', 'price_per_night', 'rating', 'created_at']
    ordering = ['-featured', '-rating', '-created_at']


class AirbnbAccommodationDetailView(RetrieveAPIView):
    """Get detailed Airbnb accommodation information"""
    queryset = AirbnbAccommodation.objects.filter(is_active=True)
    serializer_class = AirbnbAccommodationSerializer
    lookup_field = 'slug'


class FeaturedAirbnbAccommodationsView(ListAPIView):
    """Get featured Airbnb accommodations for home-yacht page slider"""
    queryset = AirbnbAccommodation.objects.filter(is_active=True, featured=True).order_by('-rating', '-created_at')
    serializer_class = AirbnbAccommodationSerializer


# AirTicket Views (HomeThree/home-agency page)
class AirTicketHeroSlideListView(ListAPIView):
    """Get active AirTicket hero slides"""
    queryset = AirTicketHeroSlide.objects.filter(is_active=True).order_by('order', '-created_at')
    serializer_class = AirTicketHeroSlideSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['is_active']
    ordering_fields = ['order', 'created_at']
    ordering = ['order', '-created_at']


class AirTicketSubHeroSlideListView(ListAPIView):
    """Get active AirTicket sub hero slides for advertisements"""
    queryset = AirTicketSubHeroSlide.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = AirTicketSubHeroSlideSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'order', 'created_at']
    ordering = ['order', 'id']


class AirTicketDestinationListView(ListAPIView):
    """Get active AirTicket destinations"""
    queryset = AirTicketDestination.objects.filter(is_active=True).order_by('-featured', 'order', 'name')
    serializer_class = AirTicketDestinationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'country', 'destination_type']
    search_fields = ['name', 'city', 'country', 'airport_code', 'description']
    ordering_fields = ['name', 'city', 'country', 'starting_price', 'order', 'created_at']
    ordering = ['-featured', 'order', 'name']


class AirTicketDestinationDetailView(RetrieveAPIView):
    """Get detailed AirTicket destination information"""
    queryset = AirTicketDestination.objects.filter(is_active=True)
    serializer_class = AirTicketDestinationSerializer
    lookup_field = 'slug'


class FeaturedAirTicketDestinationsView(ListAPIView):
    """Get featured AirTicket destinations only"""
    queryset = AirTicketDestination.objects.filter(is_active=True, featured=True).order_by('order', 'name')
    serializer_class = AirTicketDestinationSerializer


class AirTicketCategoryListView(ListAPIView):
    """Get active AirTicket categories"""
    queryset = AirTicketCategory.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = AirTicketCategorySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'order', 'created_at']
    ordering = ['order', 'name']


class AirTicketCategoryDetailView(RetrieveAPIView):
    """Get detailed AirTicket category information"""
    queryset = AirTicketCategory.objects.filter(is_active=True)
    serializer_class = AirTicketCategorySerializer
    lookup_field = 'slug'


class AirTicketAboutSectionView(ListAPIView):
    """Get active AirTicket about section content"""
    queryset = AirTicketAboutSection.objects.filter(is_active=True)
    serializer_class = AirTicketAboutSectionSerializer


class AirTicketTourSectionView(ListAPIView):
    """Get active AirTicket tour section content"""
    queryset = AirTicketTourSection.objects.filter(is_active=True)
    serializer_class = AirTicketTourSectionSerializer


class AirTicketTourListView(ListAPIView):
    """Get active AirTicket tours"""
    queryset = AirTicketTour.objects.filter(is_active=True).order_by('-featured', '-created_at')
    serializer_class = AirTicketTourSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'tour_type']
    search_fields = ['name', 'description', 'short_description']
    ordering_fields = ['name', 'price', 'duration_days', 'created_at']
    ordering = ['-featured', '-created_at']


class AirTicketTourDetailView(RetrieveAPIView):
    """Get detailed AirTicket tour information"""
    queryset = AirTicketTour.objects.filter(is_active=True)
    serializer_class = AirTicketTourSerializer
    lookup_field = 'slug'


class FeaturedAirTicketToursView(ListAPIView):
    """Get featured AirTicket tours only"""
    queryset = AirTicketTour.objects.filter(is_active=True, featured=True).order_by('-created_at')
    serializer_class = AirTicketTourSerializer


class AirTicketGalleryListView(ListAPIView):
    """Get active AirTicket gallery images"""
    queryset = AirTicketGallery.objects.filter(is_active=True).order_by('order', '-created_at')
    serializer_class = AirTicketGallerySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'destination']
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'order', 'created_at']
    ordering = ['order', '-created_at']


class FeaturedAirTicketGalleryView(ListAPIView):
    """Get featured AirTicket gallery images only"""
    queryset = AirTicketGallery.objects.filter(is_active=True, featured=True).order_by('order', '-created_at')
    serializer_class = AirTicketGallerySerializer


class AirTicketAgentListView(ListAPIView):
    """Get active AirTicket agents"""
    queryset = AirTicketAgent.objects.filter(is_active=True).order_by('-featured', 'order', 'name')
    serializer_class = AirTicketAgentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'experience_years']
    search_fields = ['name', 'position', 'bio', 'specialties']
    ordering_fields = ['name', 'position', 'experience_years', 'order', 'created_at']
    ordering = ['-featured', 'order', 'name']


class AirTicketAgentDetailView(RetrieveAPIView):
    """Get detailed AirTicket agent information"""
    queryset = AirTicketAgent.objects.filter(is_active=True)
    serializer_class = AirTicketAgentSerializer
    lookup_field = 'pk'


class FeaturedAirTicketAgentsView(ListAPIView):
    """Get featured AirTicket agents only"""
    queryset = AirTicketAgent.objects.filter(is_active=True, featured=True).order_by('order', 'name')
    serializer_class = AirTicketAgentSerializer


class AirTicketServiceListView(ListAPIView):
    """Get active AirTicket services"""
    queryset = AirTicketService.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = AirTicketServiceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['name', 'description', 'short_description']
    ordering_fields = ['name', 'order', 'created_at']
    ordering = ['order', 'name']


class AirTicketContactSectionView(ListAPIView):
    """Get active AirTicket contact section content"""
    queryset = AirTicketContact.objects.filter(is_active=True)
    serializer_class = AirTicketContactSerializer


class AirTicketTestimonialListView(ListAPIView):
    """Get active AirTicket testimonials"""
    queryset = AirTicketTestimonial.objects.filter(is_active=True).order_by('-featured', 'order', '-created_at')
    serializer_class = AirTicketTestimonialSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['featured', 'rating']
    search_fields = ['customer_name', 'testimonial_text', 'trip_destination']
    ordering_fields = ['customer_name', 'rating', 'trip_date', 'created_at']
    ordering = ['-featured', 'order', '-created_at']


class FeaturedAirTicketTestimonialsView(ListAPIView):
    """Get featured AirTicket testimonials only"""
    queryset = AirTicketTestimonial.objects.filter(is_active=True, featured=True).order_by('order', '-created_at')
    serializer_class = AirTicketTestimonialSerializer


class AirTicketBrandListView(ListAPIView):
    """Get active AirTicket brands"""
    queryset = AirTicketBrand.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = AirTicketBrandSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['brand_type', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'brand_type', 'order', 'created_at']
    ordering = ['order', 'name']


class AirTicketBlogPostListView(ListAPIView):
    """Get published AirTicket blog posts"""
    queryset = AirTicketBlogPost.objects.filter(is_published=True).order_by('-featured', '-published_at')
    serializer_class = AirTicketBlogPostListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'featured', 'author']
    search_fields = ['title', 'excerpt', 'content', 'tags']
    ordering_fields = ['title', 'published_at', 'views_count']
    ordering = ['-featured', '-published_at']


class AirTicketBlogPostDetailView(RetrieveAPIView):
    """Get detailed AirTicket blog post information"""
    queryset = AirTicketBlogPost.objects.filter(is_published=True)
    serializer_class = AirTicketBlogPostSerializer
    lookup_field = 'slug'
    
    def retrieve(self, request, *args, **kwargs):
        """Increment views count when retrieving a blog post"""
        instance = self.get_object()
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        return super().retrieve(request, *args, **kwargs)


class FeaturedAirTicketBlogPostsView(ListAPIView):
    """Get featured AirTicket blog posts only"""
    queryset = AirTicketBlogPost.objects.filter(is_published=True, featured=True).order_by('-published_at')
    serializer_class = AirTicketBlogPostListSerializer

# ================================
# Flight API Views (for home-ticket page)
# ================================

class FlightPageView(generics.GenericAPIView):
    """Get all flight page data in one response"""
    
    def get(self, request):
        # Get banner data
        banner = FlightBanner.objects.filter(is_active=True).first()
        
        # Get flight offers
        offers = FlightOffer.objects.filter(status='active')[:6]
        
        # Get destinations
        destinations = FlightDestination.objects.all()[:6]
        
        # Get services
        services = FlightService.objects.all()[:6]
        
        # Get stats
        stats = FlightStats.objects.filter(is_active=True)
        
        return Response({
            'banner': FlightBannerSerializer(banner).data if banner else None,
            'offers': FlightOfferSerializer(offers, many=True).data,
            'destinations': FlightDestinationSerializer(destinations, many=True).data,
            'services': FlightServiceSerializer(services, many=True).data,
            'stats': FlightStatsSerializer(stats, many=True).data,
        })

class AirlineListView(ListAPIView):
    """Get all airlines"""
    queryset = Airline.objects.filter(is_active=True)
    serializer_class = AirlineSerializer

class FlightDestinationListView(ListAPIView):
    """Get all flight destinations"""
    queryset = FlightDestination.objects.all()
    serializer_class = FlightDestinationSerializer
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['city', 'country', 'airport_name', 'code']
    filterset_fields = ['country']

class FlightOfferListView(ListAPIView):
    """Get all flight offers"""
    queryset = FlightOffer.objects.filter(status='active', valid_until__gte=timezone.now().date())
    serializer_class = FlightOfferSerializer
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['title', 'destination']
    filterset_fields = ['airline', 'discount_percentage']

class FlightServiceListView(ListAPIView):
    """Get all flight services"""
    queryset = FlightService.objects.all()
    serializer_class = FlightServiceSerializer

class FlightStatsListView(ListAPIView):
    """Get flight statistics"""
    queryset = FlightStats.objects.filter(is_active=True)
    serializer_class = FlightStatsSerializer


# ======================== CAR HIRE VIEWS ========================

class CarHireBannerListView(ListAPIView):
    queryset = CarHireBanner.objects.filter(is_active=True)
    serializer_class = CarHireBannerSerializer


class CarHireCompanyListView(ListAPIView):
    queryset = CarHireCompany.objects.filter(is_active=True)
    serializer_class = CarHireCompanySerializer


class CarHireLocationListView(ListAPIView):
    queryset = CarHireLocation.objects.filter(is_active=True).order_by('-is_featured', 'city')
    serializer_class = CarHireLocationSerializer


class CarHireOfferListView(ListAPIView):
    serializer_class = CarHireOfferSerializer
    
    def get_queryset(self):
        queryset = CarHireOffer.objects.filter(
            status='active',
            valid_until__gte=timezone.now().date()
        ).select_related('company', 'location').order_by('-is_featured', '-created_at')
        
        # Filter by location if provided
        location_id = self.request.query_params.get('location', None)
        if location_id:
            queryset = queryset.filter(location_id=location_id)
            
        # Filter by car category if provided
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(car_category=category)
            
        # Filter by company if provided
        company_id = self.request.query_params.get('company', None)
        if company_id:
            queryset = queryset.filter(company_id=company_id)
            
        return queryset


class CarHireOfferDetailView(RetrieveAPIView):
    queryset = CarHireOffer.objects.filter(status='active')
    serializer_class = CarHireOfferSerializer


class CarHireServiceListView(ListAPIView):
    queryset = CarHireService.objects.filter(is_active=True).order_by('order')
    serializer_class = CarHireServiceSerializer


class CarHireStatsListView(ListAPIView):
    queryset = CarHireStats.objects.filter(is_active=True).order_by('order')
    serializer_class = CarHireStatsSerializer


class FeaturedCarHireOffersView(ListAPIView):
    queryset = CarHireOffer.objects.filter(
        status='active',
        is_featured=True,
        valid_until__gte=timezone.now().date()
    ).select_related('company', 'location').order_by('-created_at')[:6]
    serializer_class = CarHireOfferSerializer


class FeaturedCarHireLocationsView(ListAPIView):
    queryset = CarHireLocation.objects.filter(
        is_active=True,
        is_featured=True
    ).order_by('city')
    serializer_class = CarHireLocationSerializer

# About Page View (for dedicated /about page)
class AboutPageView(RetrieveAPIView):
    """API view for About Us page content"""
    queryset = AboutPage.objects.all()
    serializer_class = AboutPageSerializer
    
    def get_object(self):
        # Return the first (and usually only) AboutPage object
        obj = self.queryset.first()
        if not obj:
            # Create default AboutPage if none exists
            obj = AboutPage.objects.create(
                hero_title="About Tourm",
                hero_subtitle="Welcome To Tourm", 
                hero_description="We are world reputed travel agency",
                main_title="Our Story",
                main_content="There are many variations of passages of available but the majority have suffered alteration in some form, by injected hum randomised words.",
                company_name="Tourm Travel Agency"
            )
        return obj


# ======================== HOTEL BANNER VIEWS ========================

class HotelBannerListView(ListAPIView):
    """Get active hotel banners"""
    queryset = HotelBanner.objects.filter(is_active=True)
    serializer_class = HotelBannerSerializer


class HotelServiceListView(ListAPIView):
    """Get active hotel services"""
    queryset = HotelService.objects.filter(is_active=True).order_by('order', 'title')
    serializer_class = HotelServiceSerializer


class HotelServiceFeaturedListView(ListAPIView):
    """Get featured hotel services"""
    queryset = HotelService.objects.filter(is_active=True, featured=True).order_by('order', 'title')
    serializer_class = HotelServiceSerializer


class HotelStatsListView(ListAPIView):
    """Get active hotel statistics"""
    queryset = HotelStats.objects.filter(is_active=True).order_by('order', 'label')
    serializer_class = HotelStatsSerializer


class HotelPageView(generics.GenericAPIView):
    """Get all hotel page data in one response"""
    
    def get(self, request):
        # Get banner data
        banner = HotelBanner.objects.filter(is_active=True).first()
        
        # Get featured services
        services = HotelService.objects.filter(is_active=True, featured=True).order_by('order', 'title')[:6]
        
        # Get stats
        stats = HotelStats.objects.filter(is_active=True).order_by('order', 'label')
        
        return Response({
            'banner': HotelBannerSerializer(banner).data if banner else None,
            'services': HotelServiceSerializer(services, many=True).data,
            'stats': HotelStatsSerializer(stats, many=True).data,
        })
