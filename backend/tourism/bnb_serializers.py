from rest_framework import serializers
from .models import (
    Accommodation, AccommodationType, Amenity, AccommodationImage, 
    BnBBooking, BnBReview, BnBAvailabilityCalendar, BnBAnalytics, BnBProperty
)

class AccommodationTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccommodationType
        fields = ['id', 'name', 'description', 'icon_class']

class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['id', 'name', 'icon_class', 'category']

class AccommodationImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = AccommodationImage
        fields = ['id', 'image', 'image_url', 'caption', 'is_main', 'order']
    
    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

class BnBReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = BnBReview
        fields = [
            'id', 'guest_name', 'rating', 'title', 'comment',
            'cleanliness_rating', 'location_rating', 'value_rating', 'communication_rating',
            'created_at'
        ]

class BnBAccommodationSerializer(serializers.ModelSerializer):
    """Full accommodation serializer for BnB listing details"""
    accommodation_type = AccommodationTypeSerializer(read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    images = AccommodationImageSerializer(many=True, read_only=True, context={'request': None})
    bnb_reviews = BnBReviewSerializer(many=True, read_only=True)
    main_image_url = serializers.SerializerMethodField()
    discount_percentage = serializers.SerializerMethodField()
    amenities_list = serializers.SerializerMethodField()
    bnb_property = serializers.SerializerMethodField()
    
    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'address', 'neighborhood', 'latitude', 'longitude', 'accommodation_type', 
            'bedrooms', 'bathrooms', 'beds', 'max_guests', 'property_size',
            'main_image', 'main_image_url', 'price_per_night', 'cleaning_fee',
            'service_fee_percentage', 'security_deposit', 'min_nights', 'max_nights',
            'check_in_time_start', 'check_in_time_end', 'check_out_time', 'instant_book',
            'cancellation_policy', 'house_rules', 'additional_info', 'amenities', 
            'amenities_list', 'rating', 'review_count', 'booking_count', 'featured',
            'host_name', 'host_image', 'host_bio', 'host_response_rate', 
            'host_response_time', 'host_verified', 'images', 'bnb_reviews', 
            'discount_percentage', 'bnb_property', 'created_at', 'updated_at'
        ]
    
    def get_main_image_url(self, obj):
        request = self.context.get('request')
        if obj.main_image and request:
            return request.build_absolute_uri(obj.main_image.url)
        return None
    
    def get_discount_percentage(self, obj):
        if hasattr(obj, 'bnb_property') and obj.bnb_property:
            return obj.bnb_property.get_discount_percentage()
        return 0
    
    def get_amenities_list(self, obj):
        return list(obj.amenities.values_list('name', flat=True))
    
    def get_bnb_property(self, obj):
        if hasattr(obj, 'bnb_property') and obj.bnb_property:
            return {
                'title': obj.bnb_property.title,
                'full_description': obj.bnb_property.full_description,
                'original_price': obj.bnb_property.original_price,
                'free_cancellation': obj.bnb_property.free_cancellation,
                'instant_booking': obj.bnb_property.instant_booking,
                'availability_status': obj.bnb_property.availability_status,
                'meta_title': obj.bnb_property.meta_title,
                'meta_description': obj.bnb_property.meta_description,
            }
        return None

class BnBAccommodationListSerializer(serializers.ModelSerializer):
    """Simplified serializer for accommodation listings"""
    accommodation_type = AccommodationTypeSerializer(read_only=True)
    main_image_url = serializers.SerializerMethodField()
    discount_percentage = serializers.SerializerMethodField()
    amenities_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'short_description', 'address', 'neighborhood',
            'accommodation_type', 'bedrooms', 'bathrooms', 'beds', 'max_guests',
            'price_per_night', 'main_image_url', 'rating', 'review_count',
            'instant_book', 'featured', 'discount_percentage', 'amenities_count'
        ]
    
    def get_main_image_url(self, obj):
        request = self.context.get('request')
        if obj.main_image and request:
            return request.build_absolute_uri(obj.main_image.url)
        return None
    
    def get_discount_percentage(self, obj):
        if hasattr(obj, 'bnb_property') and obj.bnb_property:
            return obj.bnb_property.get_discount_percentage()
        return 0
    
    def get_amenities_count(self, obj):
        return obj.amenities.count()

class BnBBookingSerializer(serializers.ModelSerializer):
    accommodation_name = serializers.CharField(source='accommodation.name', read_only=True)
    
    class Meta:
        model = BnBBooking
        fields = [
            'id', 'booking_id', 'accommodation', 'accommodation_name', 'check_in_date',
            'check_out_date', 'guests', 'adults', 'children', 'nights',
            'subtotal', 'taxes', 'total_amount', 'status', 'special_requests',
            'guest_name', 'guest_email', 'guest_phone', 'created_at'
        ]
        read_only_fields = ['booking_id', 'nights', 'subtotal', 'total_amount']

class BnBAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = BnBAvailabilityCalendar
        fields = ['accommodation', 'date', 'is_available', 'price_override', 'minimum_nights_override']
