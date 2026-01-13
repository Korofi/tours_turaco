from rest_framework import serializers
from .models import (
    TourType,
    Category, Destination, DestinationImage, Tour, Activity, 
    Resort, TourGuide, Service, ShopItem, Blog, Gallery, 
    Pricing, FAQ, Contact, Review, Testimonial, BrandLogo, AboutSection, HeroSlide,
    SocialMediaLink, SocialMediaPost, ServiceType, AccommodationLocation, 
    CarType, PackageType, Navigation, AccommodationType, Amenity, 
    Accommodation, AccommodationImage, AccommodationBooking,
    AirbnbHeroSlide, AirbnbAboutSection, AirbnbPropertySection, AirbnbExploreSection,
    AirbnbTeamSection, AirbnbTeamMember, AirbnbTestimonialSection, AirbnbContactSection, AirbnbTestimonial, 
    Airline, FlightDestination, FlightOffer, FlightBanner, FlightService, FlightStats,
    AirbnbBlogSection, AirbnbBlogPost, AirbnbAccommodation,
    # AirTicket models
    AirTicketHeroSlide, AirTicketSubHeroSlide, AirTicketDestination, AirTicketCategory, AirTicketAboutSection,
    AirTicketTourSection, AirTicketTour, AirTicketGallery, AirTicketAgent, AirTicketService, AirTicketContact,
    AirTicketTestimonial, AirTicketBrand, AirTicketBlogPost,
    # Tour models
    TourHeroSlide, TourDestination, TourCategory, TourAboutSection, TourGallery,
    
    TourGuideProfile, TourService, TourTestimonial, TourOffer,
    AboutPage,
    # Car Hire models
    CarHireBanner, CarHireCompany, CarHireLocation, CarHireOffer, CarHireService, CarHireStats,
    # Hotel Banner models
    HotelBanner, HotelService, HotelStats
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'image', 'is_active']


class DestinationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DestinationImage
        fields = ['id', 'image', 'caption', 'is_featured', 'order']




class TourTypeSerializer(serializers.ModelSerializer):
    """Serializer for TourType model"""
    class Meta:
        model = TourType
        fields = ['id', 'name', 'slug', 'description', 'icon', 'color', 'order', 'is_active']


class DestinationSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = DestinationImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Destination
        fields = [
            'id', 'name', 'slug', 'category', 'description', 'short_description',
            'country', 'city', 'address', 'latitude', 'longitude', 'main_image',
            'price', 'difficulty', 'duration_days', 'max_group_size', 'min_age',
            'featured', 'rating', 'review_count', 'is_active', 'images'
        ]


class DestinationListSerializer(serializers.ModelSerializer):
    """Simplified serializer for destination lists"""
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Destination
        fields = [
            'id', 'name', 'slug', 'category', 'short_description',
            'country', 'city', 'main_image', 'price', 'difficulty',
            'duration_days', 'featured', 'rating', 'review_count'
        ]


class TourGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = TourGallery
        fields = ['id', 'title', 'description', 'image', 'featured', 'order']


class TourSerializer(serializers.ModelSerializer):
    destinations = DestinationListSerializer(many=True, read_only=True)
    gallery_images = TourGallerySerializer(many=True, read_only=True, source='tourgallery_set')
    
    class Meta:
        model = Tour
        fields = [
            'id', 'name', 'slug', 'destinations', 'tour_type', 'description',
            'short_description', 'main_image', 'hero_image', 'price', 'duration_days',
            'duration_nights', 'max_group_size', 'min_group_size',
            'difficulty_level', 'includes', 'excludes', 'itinerary',
            'departure_location', 'return_location', 'overview', 'highlights',
            'what_to_expect', 'what_to_bring', 'physical_requirements',
            'age_restrictions', 'safety_information', 'cancellation_policy',
            'meeting_point', 'featured', 'rating', 'review_count', 'is_active',
            'gallery_images'
        ]


class TourListSerializer(serializers.ModelSerializer):
    """Simplified serializer for tour lists"""
    tour_type = TourTypeSerializer(read_only=True)
    class Meta:
        model = Tour
        fields = [
            'id', 'name', 'slug', 'tour_type', 'short_description',
            'main_image', 'price', 'duration_days', 'duration_nights',
            'difficulty_level', 'featured', 'rating', 'review_count'
        ]


class ActivitySerializer(serializers.ModelSerializer):
    destinations = DestinationListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Activity
        fields = [
            'id', 'name', 'slug', 'activity_type', 'description',
            'short_description', 'destinations', 'main_image', 'price',
            'duration_hours', 'min_participants', 'max_participants',
            'min_age', 'difficulty_level', 'equipment_provided',
            'requirements', 'featured', 'rating', 'review_count', 'is_active'
        ]


class ActivityListSerializer(serializers.ModelSerializer):
    """Simplified serializer for activity lists"""
    class Meta:
        model = Activity
        fields = [
            'id', 'name', 'slug', 'activity_type', 'short_description',
            'main_image', 'price', 'duration_hours', 'difficulty_level',
            'featured', 'rating', 'review_count'
        ]


class ResortSerializer(serializers.ModelSerializer):
    destination = DestinationListSerializer(read_only=True)
    
    class Meta:
        model = Resort
        fields = [
            'id', 'name', 'slug', 'destination', 'description',
            'short_description', 'address', 'star_rating', 'main_image',
            'price_per_night', 'total_rooms', 'amenities', 'policies',
            'check_in_time', 'check_out_time', 'contact_phone',
            'contact_email', 'website', 'featured', 'rating',
            'review_count', 'is_active'
        ]


class ResortListSerializer(serializers.ModelSerializer):
    """Simplified serializer for resort lists"""
    destination = DestinationListSerializer(read_only=True)
    
    class Meta:
        model = Resort
        fields = [
            'id', 'name', 'slug', 'destination', 'short_description',
            'star_rating', 'main_image', 'price_per_night',
            'featured', 'rating', 'review_count'
        ]


class TourGuideSerializer(serializers.ModelSerializer):
    specializations = CategorySerializer(many=True, read_only=True)
    destinations = DestinationListSerializer(many=True, read_only=True)
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = TourGuide
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'slug', 'bio',
            'experience_years', 'specializations', 'destinations',
            'languages', 'profile_image', 'contact_phone', 'contact_email',
            'hourly_rate', 'daily_rate', 'certifications', 'rating',
            'review_count', 'is_active'
        ]


class TourGuideListSerializer(serializers.ModelSerializer):
    """Simplified serializer for tour guide lists"""
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = TourGuide
        fields = [
            'id', 'full_name', 'slug', 'experience_years',
            'profile_image', 'hourly_rate', 'daily_rate',
            'rating', 'review_count'
        ]


class ServiceSerializer(serializers.ModelSerializer):
    available_destinations = DestinationListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Service
        fields = [
            'id', 'name', 'slug', 'service_type', 'description',
            'short_description', 'main_image', 'price', 'duration',
            'available_destinations', 'features', 'terms_conditions',
            'contact_info', 'featured', 'rating', 'review_count', 'is_active'
        ]


class ServiceListSerializer(serializers.ModelSerializer):
    """Simplified serializer for service lists"""
    class Meta:
        model = Service
        fields = [
            'id', 'name', 'slug', 'service_type', 'short_description',
            'main_image', 'price', 'duration', 'featured', 'rating', 'review_count'
        ]


class ShopItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    discounted_price = serializers.DecimalField(source='get_discounted_price', max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = ShopItem
        fields = [
            'id', 'name', 'slug', 'category', 'item_type', 'description',
            'short_description', 'main_image', 'price', 'discount_price',
            'discounted_price', 'stock_quantity', 'sku', 'weight',
            'dimensions', 'material', 'featured', 'rating', 'review_count', 'is_active'
        ]


class ShopItemListSerializer(serializers.ModelSerializer):
    """Simplified serializer for shop item lists"""
    category = CategorySerializer(read_only=True)
    discounted_price = serializers.DecimalField(source='get_discounted_price', max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = ShopItem
        fields = [
            'id', 'name', 'slug', 'category', 'item_type', 'short_description',
            'main_image', 'price', 'discount_price', 'discounted_price',
            'stock_quantity', 'featured', 'rating', 'review_count'
        ]


class BlogSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    category = CategorySerializer(read_only=True)
    related_destinations = DestinationListSerializer(many=True, read_only=True)
    related_tours = TourListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Blog
        fields = [
            'id', 'title', 'slug', 'author', 'category', 'content',
            'excerpt', 'featured_image', 'tags', 'related_destinations',
            'related_tours', 'featured', 'views_count', 'is_published',
            'published_at', 'created_at'
        ]


class BlogListSerializer(serializers.ModelSerializer):
    """Simplified serializer for blog lists"""
    author = serializers.StringRelatedField(read_only=True)
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Blog
        fields = [
            'id', 'title', 'slug', 'author', 'category', 'excerpt',
            'featured_image', 'tags', 'featured', 'views_count',
            'published_at', 'created_at'
        ]


class GallerySerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    destination = DestinationListSerializer(read_only=True)
    
    class Meta:
        model = Gallery
        fields = [
            'id', 'title', 'description', 'image', 'category',
            'destination', 'photographer', 'featured', 'order', 'is_active'
        ]


class PricingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pricing
        fields = [
            'id', 'name', 'plan_type', 'description', 'features',
            'price', 'duration', 'popular', 'is_active'
        ]


class FAQSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = FAQ
        fields = ['id', 'question', 'answer', 'category', 'order']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'name', 'email', 'phone', 'subject', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            'id', 'content_type', 'object_id', 'reviewer_name',
            'reviewer_email', 'rating', 'title', 'comment',
            'is_approved', 'created_at'
        ]
        read_only_fields = ['id', 'is_approved', 'created_at']


class TestimonialSerializer(serializers.ModelSerializer):
    """Serializer for homepage testimonials"""
    related_destination = DestinationListSerializer(read_only=True)
    related_tour = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Testimonial
        fields = [
            'id', 'reviewer_name', 'reviewer_title', 'reviewer_image',
            'testimonial_text', 'rating', 'related_destination', 'related_tour',
            'featured', 'order', 'is_active', 'created_at'
        ]


class BrandLogoSerializer(serializers.ModelSerializer):
    """Serializer for brand logos/partners"""
    class Meta:
        model = BrandLogo
        fields = [
            'id', 'name', 'logo_image', 'website_url', 'description',
            'order', 'is_active', 'created_at'
        ]


class SocialMediaLinkSerializer(serializers.ModelSerializer):
    """Serializer for social media links"""
    platform_display = serializers.CharField(source='get_platform_display', read_only=True)
    
    class Meta:
        model = SocialMediaLink
        fields = [
            'id', 'name', 'platform', 'platform_display', 'url', 'icon_class',
            'is_active', 'order', 'created_at', 'updated_at'
        ]


class SocialMediaPostSerializer(serializers.ModelSerializer):
    """Serializer for social media posts"""
    platform_display = serializers.CharField(source='get_platform_display', read_only=True)
    
    class Meta:
        model = SocialMediaPost
        fields = [
            'id', 'title', 'image', 'post_url', 'platform', 'platform_display',
            'is_featured', 'is_active', 'order', 'posted_date', 
            'created_at', 'updated_at'
        ]


class AboutSectionSerializer(serializers.ModelSerializer):
    """Serializer for About Section content"""
    class Meta:
        model = AboutSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'image1', 'image2', 'image3',
            'feature1_icon', 'feature1_title', 'feature1_description',
            'feature2_icon', 'feature2_title', 'feature2_description',
            'button_text', 'button_link', 'is_active', 'updated_at'
        ]


class HeroSlideSerializer(serializers.ModelSerializer):
    """Serializer for Hero Slide content"""
    class Meta:
        model = HeroSlide
        fields = [
            'id', 'title', 'subtitle', 'description', 'background_image',
            'primary_button_text', 'primary_button_link',
            'secondary_button_text', 'secondary_button_link',
            'order', 'is_active', 'created_at', 'updated_at'
        ]


class ServiceTypeSerializer(serializers.ModelSerializer):
    """Serializer for Service Type options"""
    class Meta:
        model = ServiceType
        fields = [
            'id', 'name', 'icon_class', 'description', 'is_active', 'order'
        ]


class AccommodationLocationSerializer(serializers.ModelSerializer):
    """Serializer for Accommodation Location options"""
    destination = DestinationListSerializer(read_only=True)
    
    class Meta:
        model = AccommodationLocation
        fields = [
            'id', 'name', 'location', 'destination', 'star_rating', 
            'description', 'image', 'price_range', 'is_active', 'order'
        ]


class CarTypeSerializer(serializers.ModelSerializer):
    """Serializer for Car Type options"""
    class Meta:
        model = CarType
        fields = [
            'id', 'name', 'description', 'icon_class', 'features', 
            'typical_models', 'passenger_capacity', 'luggage_capacity', 
            'fuel_type', 'transmission', 'is_active', 'order'
        ]


class PackageTypeSerializer(serializers.ModelSerializer):
    """Serializer for Package Type options"""
    class Meta:
        model = PackageType
        fields = [
            'id', 'name', 'description', 'icon_class', 'target_audience', 
            'typical_duration', 'includes', 'highlights', 'min_group_size', 
            'max_group_size', 'is_active', 'order'
        ]


class NavigationSerializer(serializers.ModelSerializer):
    """Serializer for Navigation menu items"""
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = Navigation
        fields = [
            'id', 'title', 'slug', 'link_type', 'url', 'parent', 
            'icon_class', 'css_class', 'order', 'is_active', 
            'open_in_new_tab', 'highlight', 'show_badge', 'badge_text',
            'children'
        ]
    
    def get_children(self, obj):
        """Get child navigation items for dropdowns"""
        children = obj.get_children()
        return NavigationSerializer(children, many=True, context=self.context).data


# Airbnb Related Serializers

class AccommodationTypeSerializer(serializers.ModelSerializer):
    """Serializer for Accommodation Type options"""
    class Meta:
        model = AccommodationType
        fields = [
            'id', 'name', 'slug', 'description', 'icon_class', 'is_active'
        ]


class AmenitySerializer(serializers.ModelSerializer):
    """Serializer for Amenity options"""
    class Meta:
        model = Amenity
        fields = [
            'id', 'name', 'icon_class', 'category', 'order', 'is_active'
        ]


class AccommodationImageSerializer(serializers.ModelSerializer):
    """Serializer for Accommodation Images"""
    class Meta:
        model = AccommodationImage
        fields = ['id', 'image', 'caption', 'is_featured', 'order', 'created_at']


class AccommodationListSerializer(serializers.ModelSerializer):
    """Simplified serializer for accommodation lists"""
    accommodation_type = AccommodationTypeSerializer(read_only=True)
    destination = DestinationListSerializer(read_only=True)
    
    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'accommodation_type', 'destination',
            'main_image', 'price_per_night', 'bedrooms', 'bathrooms',
            'max_guests', 'rating', 'review_count'
        ]


class AccommodationSerializer(serializers.ModelSerializer):
    """Full serializer for Accommodation details"""
    accommodation_type = AccommodationTypeSerializer(read_only=True)
    destination = DestinationListSerializer(read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    images = AccommodationImageSerializer(many=True, read_only=True, source='images')
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'accommodation_type', 'destination', 'description',
            'address', 'neighborhood', 'latitude', 'longitude', 'bedrooms', 'bathrooms', 
            'max_guests', 'property_size', 'price_per_night', 'cleaning_fee', 
            'service_fee_percentage', 'security_deposit', 'host_name', 'host_bio',
            'amenities', 'check_in_time_start', 'check_in_time_end', 'check_out_time', 'house_rules',
            'cancellation_policy', 'main_image', 'images',
            'is_active', 'featured', 'verified', 'rating', 'review_count', 'total_price', 'created_at'
        ]
    
    def get_total_price(self, obj):
        """Calculate total price including fees using model helper"""
        try:
            return float(obj.get_total_price(1))
        except Exception:
            return float(obj.price_per_night or 0)


class AccommodationBookingSerializer(serializers.ModelSerializer):
    """Serializer for Accommodation Booking"""
    accommodation = AccommodationListSerializer(read_only=True)
    accommodation_id = serializers.IntegerField(write_only=True)
    nights_count = serializers.SerializerMethodField()
    
    class Meta:
        model = AccommodationBooking
        fields = [
            'id', 'booking_reference', 'accommodation', 'accommodation_id',
            'guest_name', 'guest_email', 'guest_phone', 'guest_count', 'adults', 'children',
            'check_in', 'check_out', 'nights', 'nights_count',
            'base_price', 'cleaning_fee', 'service_fee', 'security_deposit',
            'total_price', 'status', 'special_requests', 'host_notes', 'admin_notes',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'booking_reference', 'nights', 'base_price',
            'cleaning_fee', 'service_fee', 'security_deposit', 'total_price', 
            'created_at', 'updated_at'
        ]
    
    def get_nights_count(self, obj):
        """Get number of nights for the booking"""
        return obj.nights


# Airbnb Page Specific Serializers
class AirbnbHeroSlideSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Hero Slides"""
    class Meta:
        model = AirbnbHeroSlide
        fields = [
            'id', 'subtitle', 'title', 'background_image',
            'primary_button_text', 'primary_button_link',
            'secondary_button_text', 'secondary_button_link',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')


class AirbnbAboutSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb About Section"""
    class Meta:
        model = AirbnbAboutSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'image1', 'image2', 'video_url',
            'feature1_icon', 'feature1_title', 'feature1_description',
            'feature2_icon', 'feature2_title', 'feature2_description',
            'feature3_icon', 'feature3_title', 'feature3_description',
            'button_text', 'button_link', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbPropertySectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Property Section"""
    class Meta:
        model = AirbnbPropertySection
        fields = [
            'id', 'subtitle', 'title', 'description', 'background_image', 'section_image',
            'button_text', 'button_link', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbExploreSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Explore Section"""
    gallery_images = serializers.SerializerMethodField()
    
    class Meta:
        model = AirbnbExploreSection
        fields = [
            'id', 'subtitle', 'title', 'description',
            'gallery_image_1', 'gallery_image_2', 'gallery_image_3', 'gallery_image_4',
            'gallery_image_5', 'gallery_image_6', 'gallery_image_7', 'gallery_image_8',
            'gallery_images', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)
    
    def get_gallery_images(self, obj):
        """Return a list of non-empty gallery images"""
        request = self.context.get('request')
        images = []
        for i in range(1, 9):
            image_field = getattr(obj, f'gallery_image_{i}')
            if image_field:
                image_url = image_field.url
                if request:
                    image_url = request.build_absolute_uri(image_url)
                images.append({
                    'id': i,
                    'url': image_url,
                    'name': image_field.name
                })
        return images


class AirbnbTeamSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Team Section"""
    class Meta:
        model = AirbnbTeamSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbTeamMemberSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Team Members"""
    social_media_links = serializers.SerializerMethodField()
    full_contact_info = serializers.SerializerMethodField()
    
    class Meta:
        model = AirbnbTeamMember
        fields = [
            'id', 'name', 'position', 'bio', 'image', 'email', 'phone',
            'linkedin_url', 'twitter_url', 'instagram_url', 'facebook_url',
            'youtube_url', 'experience_years', 'specialties', 'languages', 'featured',
            'order', 'is_active', 'social_media_links', 'full_contact_info',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_social_media_links(self, obj):
        """Get formatted social media links with platform and icon info"""
        return obj.get_social_links()
    
    def get_full_contact_info(self, obj):
        """Get formatted contact information"""
        contact_info = {}
        if obj.email:
            contact_info['email'] = obj.email
        if obj.phone:
            contact_info['phone'] = obj.phone
        return contact_info if contact_info else None


class AirbnbTestimonialSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Testimonial Section"""
    class Meta:
        model = AirbnbTestimonialSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbContactSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Contact Section"""
    class Meta:
        model = AirbnbContactSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'contact_image',
            'phone', 'email', 'address', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbTestimonialSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Testimonials"""
    class Meta:
        model = AirbnbTestimonial
        fields = [
            'id', 'reviewer_name', 'reviewer_title', 'reviewer_image',
            'testimonial_text', 'rating', 'property_stayed', 'stay_date',
            'featured', 'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')


class AirbnbBlogSectionSerializer(serializers.ModelSerializer):
    """Serializer for Airbnb Blog Section"""
    class Meta:
        model = AirbnbBlogSection
        fields = [
            'id', 'subtitle', 'title', 'description', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)


class AirbnbBlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = AirbnbBlogPost
        fields = '__all__'


class AirbnbAccommodationSerializer(serializers.ModelSerializer):
    main_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirbnbAccommodation
        fields = [
            'id', 'name', 'slug', 'property_type', 'description', 'short_description',
            'bedrooms', 'bathrooms', 'max_guests', 'main_image', 'main_image_url',
            'price_per_night', 'host_name', 'rating', 'review_count',
            'featured', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_main_image_url(self, obj):
        if obj.main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.main_image.url)
            return obj.main_image.url
        return None


class AirbnbBlogPostListSerializer(serializers.ModelSerializer):
    """Simplified serializer for Airbnb blog post lists"""
    class Meta:
        model = AirbnbBlogPost
        fields = [
            'id', 'title', 'slug', 'excerpt', 'featured_image',
            'author', 'category', 'featured', 'views_count',
            'published_at', 'created_at'
        ]


# AirTicket Serializers (HomeThree/home-agency page)
class AirTicketHeroSlideSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Hero Slides"""
    background_image_url = serializers.SerializerMethodField()
    background_video_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketHeroSlide
        fields = [
            'id', 'title', 'subtitle', 'description', 'slide_type',
            'background_image', 'background_image_url', 'background_video', 'background_video_url',
            'primary_button_text', 'primary_button_link',
            'secondary_button_text', 'secondary_button_link', 'order',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_background_image_url(self, obj):
        if obj.background_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.background_image.url)
            return obj.background_image.url
        return None
    
    def get_background_video_url(self, obj):
        if obj.background_video:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.background_video.url)
            return obj.background_video.url
        return None


class AirTicketSubHeroSlideSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Sub Hero Slides"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketSubHeroSlide
        fields = [
            'id', 'title', 'description', 'image', 'image_url',
            'link_url', 'link_text', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AirTicketDestinationSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Destinations"""
    main_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketDestination
        fields = [
            'id', 'name', 'slug', 'city', 'country', 'airport_code',
            'destination_type', 'description', 'short_description',
            'main_image', 'main_image_url', 'starting_price',
            'average_flight_time', 'best_time_to_visit', 'popular_airlines',
            'featured', 'is_active', 'order', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_main_image_url(self, obj):
        if obj.main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.main_image.url)
            return obj.main_image.url
        return None


class AirTicketCategorySerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Categories"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketCategory
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'price_range', 'features', 'icon_class', 'image', 'image_url',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AirTicketAboutSectionSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket About Section"""
    image1_url = serializers.SerializerMethodField()
    image2_url = serializers.SerializerMethodField()
    image3_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketAboutSection
        fields = [
            'id', 'subtitle', 'title', 'description', 
            'image1', 'image1_url', 'image2', 'image2_url', 'image3', 'image3_url',
            'video_url', 'feature1_icon', 'feature1_title', 'feature1_description', 
            'feature2_icon', 'feature2_title', 'feature2_description',
            'feature3_icon', 'feature3_title', 'feature3_description',
            'button_text', 'button_link', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)
    
    def get_image1_url(self, obj):
        if obj.image1:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image1.url)
            return obj.image1.url
        return None
    
    def get_image2_url(self, obj):
        if obj.image2:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image2.url)
            return obj.image2.url
        return None
    
    def get_image3_url(self, obj):
        if obj.image3:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image3.url)
            return obj.image3.url
        return None


class AirTicketTourSectionSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Tour Section"""
    background_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketTourSection
        fields = [
            'id', 'subtitle', 'title', 'description',
            'background_image', 'background_image_url',
            'show_tour_packages', 'tour_tab_label',
            'show_hotels', 'hotel_tab_label',
            'show_transport', 'transport_tab_label',
            'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)
    
    def get_background_image_url(self, obj):
        if obj.background_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.background_image.url)
            return obj.background_image.url
        return None


class AirTicketTourSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket tours"""
    tour_type = TourTypeSerializer(read_only=True)
    """Serializer for AirTicket Tours"""
    main_image_url = serializers.SerializerMethodField()
    destinations = AirTicketDestinationSerializer(many=True, read_only=True)
    
    class Meta:
        model = AirTicketTour
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'destinations', 'tour_type', 'price', 'duration_days', 'max_passengers',
            'includes', 'excludes', 'main_image', 'main_image_url',
            'featured', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_main_image_url(self, obj):
        if obj.main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.main_image.url)
            return obj.main_image.url
        return None


class AirTicketGallerySerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Gallery"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketGallery
        fields = [
            'id', 'title', 'description', 'image', 'image_url',
            'destination', 'featured', 'order', 'is_active', 'created_at'
        ]
        read_only_fields = ('created_at',)
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AirTicketAgentSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Agents"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketAgent
        fields = [
            'id', 'name', 'position', 'bio', 'image', 'image_url',
            'email', 'phone', 'experience_years', 'specialties', 'languages',
            'linkedin_url', 'twitter_url', 'facebook_url',
            'featured', 'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AirTicketServiceSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Services"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketService
        fields = [
            'id', 'name', 'description', 'short_description',
            'icon_class', 'image', 'image_url', 'features', 'price',
            'is_active', 'order', 'created_at'
        ]
        read_only_fields = ('created_at',)
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AirTicketContactSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Contact Section"""
    contact_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketContact
        fields = [
            'id', 'title', 'subtitle', 'description', 'phone', 'email',
            'address', 'office_hours', 'contact_image', 'contact_image_url',
            'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)
    
    def get_contact_image_url(self, obj):
        if obj.contact_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.contact_image.url)
            return obj.contact_image.url
        return None


class AirTicketTestimonialSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Testimonials"""
    customer_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketTestimonial
        fields = [
            'id', 'customer_name', 'customer_title', 'customer_image', 'customer_image_url',
            'testimonial_text', 'rating', 'trip_destination', 'trip_date',
            'featured', 'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_customer_image_url(self, obj):
        if obj.customer_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.customer_image.url)
            return obj.customer_image.url
        return None


class AirTicketBrandSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Brands"""
    logo_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketBrand
        fields = [
            'id', 'name', 'logo_image', 'logo_image_url', 'website_url',
            'description', 'brand_type', 'order', 'is_active', 'created_at'
        ]
        read_only_fields = ('created_at',)
    
    def get_logo_image_url(self, obj):
        if obj.logo_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.logo_image.url)
            return obj.logo_image.url
        return None


class AirTicketBlogPostSerializer(serializers.ModelSerializer):
    """Serializer for AirTicket Blog Posts"""
    featured_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketBlogPost
        fields = [
            'id', 'title', 'slug', 'excerpt', 'content', 'featured_image',
            'featured_image_url', 'author', 'category', 'tags', 'meta_description',
            'featured', 'is_published', 'views_count', 'published_at',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('views_count', 'published_at', 'created_at', 'updated_at')
    
    def get_featured_image_url(self, obj):
        if obj.featured_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.featured_image.url)
            return obj.featured_image.url
        return None



# Tour Models Serializers (for home-tour page)
class TourHeroSlideSerializer(serializers.ModelSerializer):
    """Serializer for Tour Hero Slides"""
    background_image_url = serializers.SerializerMethodField()
    background_video_url = serializers.SerializerMethodField()
    
    class Meta:
        model = TourHeroSlide
        fields = [
            'id', 'title', 'subtitle', 'description', 'slide_type',
            'background_image', 'background_image_url', 'background_video', 'background_video_url',
            'primary_button_text', 'primary_button_link',
            'secondary_button_text', 'secondary_button_link', 'order',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_background_image_url(self, obj):
        if obj.background_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.background_image.url)
            return obj.background_image.url
        return None
    
    def get_background_video_url(self, obj):
        if obj.background_video:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.background_video.url)
            return obj.background_video.url
        return None


class TourDestinationSerializer(serializers.ModelSerializer):
    """Serializer for Tour Destinations"""
    main_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = TourDestination
        fields = [
            'id', 'name', 'slug', 'city', 'country', 'description', 'short_description',
            'main_image', 'main_image_url', 'starting_price', 'tour_count',
            'best_time_to_visit', 'popular_activities', 'featured', 'is_active',
            'order', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_main_image_url(self, obj):
        if obj.main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.main_image.url)
            return obj.main_image.url
        return None


class TourOfferSerializer(serializers.ModelSerializer):
    """Serializer for Tour Offers - Special deals and discount offers"""
    image_url = serializers.SerializerMethodField()
    related_tour = TourListSerializer(read_only=True)
    related_destination = TourDestinationSerializer(read_only=True)
    is_expired = serializers.SerializerMethodField()
    time_remaining = serializers.SerializerMethodField()
    
    class Meta:
        model = TourOffer
        fields = [
            'id', 'title', 'subtitle', 'main_title', 'description',
            'price', 'original_price', 'discount_percentage',
            'image', 'image_url', 'offer_expires_at',
            'button_text', 'button_link',
            'related_tour', 'related_destination',
            'is_active', 'featured', 'order',
            'is_expired', 'time_remaining',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None
    
    def get_is_expired(self, obj):
        """Check if the offer has expired"""
        return obj.is_expired()
    
    def get_time_remaining(self, obj):
        """Get time remaining until expiry in a structured format"""
        time_remaining = obj.time_remaining()
        if time_remaining is None:
            return None
        
        total_seconds = int(time_remaining.total_seconds())
        if total_seconds <= 0:
            return {'days': 0, 'hours': 0, 'minutes': 0, 'seconds': 0}
        
        days = total_seconds // (24 * 3600)
        hours = (total_seconds % (24 * 3600)) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        return {
            'days': days,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds,
            'total_seconds': total_seconds
        }


class TourOfferListSerializer(serializers.ModelSerializer):
    """Simplified serializer for Tour Offer lists"""
    image_url = serializers.SerializerMethodField()
    is_expired = serializers.SerializerMethodField()
    
    class Meta:
        model = TourOffer
        fields = [
            'id', 'title', 'price', 'discount_percentage',
            'image', 'image_url', 'offer_expires_at',
            'featured', 'order', 'is_expired'
        ]
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None
    
    def get_is_expired(self, obj):
        """Check if the offer has expired"""
        return obj.is_expired()


class TourCategorySerializer(serializers.ModelSerializer):
    """Serializer for Tour Categories"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = TourCategory
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'price_range', 'features', 'icon_class', 'image', 'image_url',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class TourAboutSectionSerializer(serializers.ModelSerializer):
    """Serializer for Tour About Section"""
    image1_url = serializers.SerializerMethodField()
    image2_url = serializers.SerializerMethodField()
    image3_url = serializers.SerializerMethodField()
    
    class Meta:
        model = TourAboutSection
        fields = [
            'id', 'subtitle', 'title', 'description', 
            'image1', 'image1_url', 'image2', 'image2_url', 'image3', 'image3_url',
            'video_url', 'feature1_icon', 'feature1_title', 'feature1_description', 
            'feature2_icon', 'feature2_title', 'feature2_description',
            'feature3_icon', 'feature3_title', 'feature3_description',
            'button_text', 'button_link', 'is_active', 'updated_at'
        ]
        read_only_fields = ('updated_at',)
    
    def get_image1_url(self, obj):
        if obj.image1:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image1.url)
            return obj.image1.url
        return None
    
    def get_image2_url(self, obj):
        if obj.image2:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image2.url)
            return obj.image2.url
        return None
    
    def get_image3_url(self, obj):
        if obj.image3:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image3.url)
            return obj.image3.url
        return None


class TourGallerySerializer(serializers.ModelSerializer):
    """Serializer for Tour Gallery"""
    image_url = serializers.SerializerMethodField()
    destination = TourDestinationSerializer(read_only=True)
    tour = TourListSerializer(read_only=True)
    
    class Meta:
        model = TourGallery
        fields = [
            'id', 'title', 'description', 'image', 'image_url',
            'destination', 'tour', 'featured', 'order', 'is_active', 'created_at'
        ]
        read_only_fields = ('created_at',)
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class TourGuideProfileSerializer(serializers.ModelSerializer):
    """Serializer for Tour Guide Profiles"""
    image_url = serializers.SerializerMethodField()
    tour_categories = TourCategorySerializer(many=True, read_only=True)
    social_media_links = serializers.SerializerMethodField()
    
    class Meta:
        model = TourGuideProfile
        fields = [
            'id', 'name', 'position', 'bio', 'image', 'image_url',
            'email', 'phone', 'experience_years', 'specialties', 'languages',
            'tour_categories', 'linkedin_url', 'twitter_url', 'facebook_url', 
            'instagram_url', 'social_media_links', 'featured', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None
    
    def get_social_media_links(self, obj):
        """Get formatted social media links with platform and icon info"""
        social_links = []
        social_platforms = [
            ('linkedin', obj.linkedin_url, 'fab fa-linkedin-in'),
            ('twitter', obj.twitter_url, 'fab fa-twitter'),
            ('facebook', obj.facebook_url, 'fab fa-facebook-f'),
            ('instagram', obj.instagram_url, 'fab fa-instagram'),
        ]
        
        for platform, url, icon_class in social_platforms:
            if url:
                social_links.append({
                    'platform': platform,
                    'url': url,
                    'icon_class': icon_class
                })
        
        return social_links


class TourServiceSerializer(serializers.ModelSerializer):
    """Serializer for Tour Services"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = TourService
        fields = [
            'id', 'name', 'description', 'short_description',
            'icon_class', 'image', 'image_url', 'features', 'price',
            'is_active', 'order', 'created_at'
        ]
        read_only_fields = ('created_at',)
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class TourTestimonialSerializer(serializers.ModelSerializer):
    """Serializer for Tour Testimonials"""
    customer_image_url = serializers.SerializerMethodField()
    tour_taken = TourListSerializer(read_only=True)
    
    class Meta:
        model = TourTestimonial
        fields = [
            'id', 'customer_name', 'customer_title', 'customer_image', 'customer_image_url',
            'testimonial_text', 'rating', 'tour_taken', 'tour_destination', 'tour_date',
            'featured', 'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')
    
    def get_customer_image_url(self, obj):
        if obj.customer_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.customer_image.url)
            return obj.customer_image.url
        return None


class AirTicketBlogPostListSerializer(serializers.ModelSerializer):
    """Simplified serializer for AirTicket blog post lists"""
    featured_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AirTicketBlogPost
        fields = [
            'id', 'title', 'slug', 'excerpt', 'featured_image', 'featured_image_url',
            'author', 'category', 'featured', 'views_count',
            'published_at', 'created_at'
        ]
    
    def get_featured_image_url(self, obj):
        if obj.featured_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.featured_image.url)
            return obj.featured_image.url
        return None


class AboutPageSerializer(serializers.ModelSerializer):
    """Serializer for About Page content"""
    
    class Meta:
        model = AboutPage
        fields = [
            # Hero Section
            'hero_title', 'hero_subtitle', 'hero_description', 'hero_image',
            # Main Content
            'main_title', 'main_content',
            # Company Info
            'company_name', 'established_year', 'mission_statement', 'vision_statement',
            # Images
            'about_image1', 'about_image2', 'about_image3',
            # Statistics
            'years_experience', 'happy_customers', 'destinations_covered', 'team_members',
            # Values
            'value1_title', 'value1_description', 'value1_icon',
            'value2_title', 'value2_description', 'value2_icon',
            'value3_title', 'value3_description', 'value3_icon',
            # CTA
            'cta_title', 'cta_description', 'cta_button_text', 'cta_button_link',
            # Meta
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ('created_at', 'updated_at')



# Flight-related serializers
class AirlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Airline
        fields = ['id', 'name', 'code', 'logo', 'is_active']


class FlightDestinationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightDestination
        fields = [
            'id', 'city', 'country', 'airport_code', 'image', 'description',
            'starting_price', 'flights_per_day', 'is_active', 'is_featured'
        ]


class FlightOfferSerializer(serializers.ModelSerializer):
    airline = AirlineSerializer(read_only=True)
    from_destination = FlightDestinationSerializer(read_only=True)
    to_destination = FlightDestinationSerializer(read_only=True)

    class Meta:
        model = FlightOffer
        fields = [
            'id', 'title', 'airline', 'from_destination', 'to_destination',
            'original_price', 'discounted_price', 'discount_percentage',
            'duration', 'stops', 'valid_until', 'status', 'is_featured'
        ]


class FlightBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightBanner
        fields = ['id', 'title', 'subtitle', 'background_image', 'is_active']


class FlightServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightService
        fields = ['id', 'title', 'description', 'icon', 'color', 'is_active', 'order']


class FlightStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightStats
        fields = ['id', 'label', 'value', 'is_active', 'order']


class FlightPageDataSerializer(serializers.Serializer):
    """Combined serializer for all flight page data"""
    banner = FlightBannerSerializer()
    offers = FlightOfferSerializer(many=True)
    destinations = FlightDestinationSerializer(many=True)
    services = FlightServiceSerializer(many=True)
    stats = FlightStatsSerializer(many=True)


# ======================== CAR HIRE SERIALIZERS ========================

class CarHireCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = CarHireCompany
        fields = ['id', 'name', 'code', 'logo', 'description', 'website_url']


class CarHireLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarHireLocation
        fields = [
            'id', 'city', 'country', 'airport_code', 'location_type', 'address',
            'image', 'description', 'latitude', 'longitude', 'starting_price'
        ]


class CarHireOfferSerializer(serializers.ModelSerializer):
    company = CarHireCompanySerializer(read_only=True)
    location = CarHireLocationSerializer(read_only=True)
    
    class Meta:
        model = CarHireOffer
        fields = [
            'id', 'title', 'description', 'company', 'location', 'car_category',
            'car_model_example', 'image', 'original_price', 'discounted_price',
            'discount_percentage', 'price_unit', 'transmission', 'fuel_type',
            'passenger_capacity', 'luggage_capacity', 'valid_until', 'status'
        ]


class CarHireBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarHireBanner
        fields = [
            'id', 'title', 'subtitle', 'description', 'background_image',
            'button_text', 'button_link'
        ]


class CarHireServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarHireService
        fields = ['id', 'title', 'description', 'icon', 'color', 'order']


class CarHireStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarHireStats
        fields = ['id', 'label', 'value', 'description', 'icon_class', 'order']


# ======================== HOTEL BANNER SERIALIZERS ========================

class HotelBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelBanner
        fields = [
            'id', 'title', 'subtitle', 'description', 'background_image',
            'button_text', 'button_link', 'is_active'
        ]


class HotelServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelService
        fields = [
            'id', 'title', 'description', 'short_description', 
            'icon_class', 'color_class', 'featured', 'order'
        ]


class HotelStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelStats
        fields = ['id', 'label', 'value', 'description', 'icon_class', 'order']


class HotelPageDataSerializer(serializers.Serializer):
    """Combined serializer for all hotel page data"""
    banner = HotelBannerSerializer()
    services = HotelServiceSerializer(many=True)
    stats = HotelStatsSerializer(many=True)
