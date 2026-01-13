from rest_framework import generics, filters, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Count, Avg
from datetime import datetime, date
import django_filters

from .models import (
    Accommodation, AccommodationType, Amenity, AccommodationImage, 
    BnBBooking, BnBReview, BnBAvailabilityCalendar
)
from .bnb_serializers import (
    BnBAccommodationSerializer, BnBAccommodationListSerializer, AccommodationTypeSerializer,
    AmenitySerializer, BnBBookingSerializer, BnBReviewSerializer,
    BnBAvailabilitySerializer
)

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 100

class BnBAccommodationFilter(django_filters.FilterSet):
    """Custom filter for BnB accommodations"""
    min_price = django_filters.NumberFilter(field_name="price_per_night", lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name="price_per_night", lookup_expr='lte')
    guests = django_filters.NumberFilter(field_name="max_guests", lookup_expr='gte')
    bedrooms = django_filters.NumberFilter(field_name="bedrooms", lookup_expr='gte')
    bathrooms = django_filters.NumberFilter(field_name="bathrooms", lookup_expr='gte')
    accommodation_type = django_filters.ModelChoiceFilter(queryset=AccommodationType.objects.all())
    amenities = django_filters.ModelMultipleChoiceFilter(
        field_name='amenities',
        queryset=Amenity.objects.all(),
        conjoined=True  # All amenities must be present (AND logic)
    )
    rating = django_filters.NumberFilter(field_name="rating", lookup_expr='gte')
    location = django_filters.CharFilter(method='filter_location')
    instant_book = django_filters.BooleanFilter(field_name="instant_book")
    featured = django_filters.BooleanFilter(field_name="featured")

    class Meta:
        model = Accommodation
        fields = ['min_price', 'max_price', 'guests', 'bedrooms', 'bathrooms', 
                 'accommodation_type', 'amenities', 'rating', 'location', 
                 'instant_book', 'featured']

    def filter_location(self, queryset, name, value):
        """Filter by location - searches in address, neighborhood, destination fields"""
        return queryset.filter(
            Q(address__icontains=value) | 
            Q(neighborhood__icontains=value) | 
            Q(destination__city__icontains=value) |
            Q(destination__country__icontains=value)
        )

class BnBAccommodationListView(generics.ListAPIView):
    """List all BnB accommodations with filtering and pagination"""
    queryset = Accommodation.objects.filter(is_active=True).select_related('accommodation_type', 'destination').prefetch_related('amenities')
    serializer_class = BnBAccommodationListSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = BnBAccommodationFilter
    search_fields = ['name', 'address', 'neighborhood', 'destination__city', 'destination__country', 'description']
    ordering_fields = ['price_per_night', 'rating', 'created_at', 'review_count']
    ordering = ['-featured', '-rating', 'price_per_night']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Add availability filtering if check-in/check-out dates provided
        check_in = self.request.query_params.get('check_in')
        check_out = self.request.query_params.get('check_out')
        
        if check_in and check_out:
            try:
                check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
                check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
                
                # Exclude accommodations with bookings in the date range
                unavailable_accommodations = BnBBooking.objects.filter(
                    check_in_date__lt=check_out_date,
                    check_out_date__gt=check_in_date,
                    status__in=['confirmed', 'pending']
                ).values_list('accommodation_id', flat=True)
                
                queryset = queryset.exclude(id__in=unavailable_accommodations)
                
                # Also exclude properties marked as unavailable in calendar
                unavailable_calendar = BnBAvailabilityCalendar.objects.filter(
                    date__range=[check_in_date, check_out_date],
                    is_available=False
                ).values_list('accommodation_id', flat=True)
                
                queryset = queryset.exclude(id__in=unavailable_calendar)
                
            except ValueError:
                pass  # Invalid date format, ignore filtering
        
        return queryset

class BnBAccommodationDetailView(generics.RetrieveAPIView):
    """Get detailed view of a single BnB accommodation"""
    queryset = Accommodation.objects.filter(is_active=True).select_related('accommodation_type', 'destination').prefetch_related(
        'amenities', 'images', 'bnb_reviews'
    )
    serializer_class = BnBAccommodationSerializer
    lookup_field = 'slug'

class AccommodationTypeListView(generics.ListAPIView):
    """List all accommodation types"""
    queryset = AccommodationType.objects.filter(is_active=True)
    serializer_class = AccommodationTypeSerializer

class AmenityListView(generics.ListAPIView):
    """List all amenities"""
    queryset = Amenity.objects.filter(is_active=True)
    serializer_class = AmenitySerializer

class BnBBookingCreateView(generics.CreateAPIView):
    """Create a new booking"""
    queryset = BnBBooking.objects.all()
    serializer_class = BnBBookingSerializer

    def perform_create(self, serializer):
        """Custom logic when creating booking"""
        booking = serializer.save()
        # You can add email notifications, payment processing here
        return booking

@api_view(['GET'])
def bnb_search_suggestions(request):
    """Get search suggestions for locations"""
    query = request.GET.get('q', '').strip()
    if len(query) < 2:
        return Response([])
    
    # Get unique locations from accommodations
    locations = Accommodation.objects.filter(
        is_active=True
    ).filter(
        Q(destination__city__icontains=query) | 
        Q(destination__country__icontains=query) |
        Q(address__icontains=query) |
        Q(neighborhood__icontains=query)
    ).values('destination__city', 'destination__country', 'neighborhood').distinct()[:10]
    
    suggestions = []
    for loc in locations:
        if loc['neighborhood']:
            suggestions.append({
                'value': f"{loc['neighborhood']}, {loc['destination__city']}, {loc['destination__country']}",
                'neighborhood': loc['neighborhood'],
                'city': loc['destination__city'],
                'country': loc['destination__country']
            })
        else:
            suggestions.append({
                'value': f"{loc['destination__city']}, {loc['destination__country']}",
                'city': loc['destination__city'],
                'country': loc['destination__country']
            })
    
    return Response(suggestions)

@api_view(['GET'])
def bnb_accommodation_availability(request, accommodation_id):
    """Check availability for an accommodation in given date range"""
    try:
        accommodation = Accommodation.objects.get(id=accommodation_id)
    except Accommodation.DoesNotExist:
        return Response({'error': 'Accommodation not found'}, status=status.HTTP_404_NOT_FOUND)
    
    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    
    if not check_in or not check_out:
        return Response({'error': 'check_in and check_out dates required'}, 
                       status=status.HTTP_400_BAD_REQUEST)
    
    try:
        check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
        
        # Check for conflicting bookings
        conflicting_bookings = BnBBooking.objects.filter(
            accommodation=accommodation,
            check_in_date__lt=check_out_date,
            check_out_date__gt=check_in_date,
            status__in=['confirmed', 'pending']
        ).exists()
        
        # Check availability calendar
        unavailable_dates = BnBAvailabilityCalendar.objects.filter(
            accommodation=accommodation,
            date__range=[check_in_date, check_out_date],
            is_available=False
        ).exists()
        
        is_available = not (conflicting_bookings or unavailable_dates)
        
        return Response({
            'available': is_available,
            'accommodation_id': accommodation_id,
            'check_in': check_in,
            'check_out': check_out
        })
        
    except ValueError:
        return Response({'error': 'Invalid date format. Use YYYY-MM-DD'}, 
                       status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def bnb_accommodation_stats(request):
    """Get overall accommodation statistics"""
    stats = {
        'total_accommodations': Accommodation.objects.filter(is_active=True).count(),
        'total_bookings': BnBBooking.objects.count(),
        'average_rating': Accommodation.objects.aggregate(Avg('rating'))['rating__avg'] or 0,
        'accommodation_types': AccommodationType.objects.annotate(
            count=Count('accommodations')
        ).values('name', 'count'),
        'popular_amenities': Amenity.objects.annotate(
            count=Count('accommodations')
        ).order_by('-count')[:10].values('name', 'count')
    }
    return Response(stats)

@api_view(['GET'])
def bnb_featured_accommodations(request):
    """Get featured accommodations"""
    accommodations = Accommodation.objects.filter(
        is_active=True, 
        featured=True
    ).select_related('accommodation_type', 'destination').prefetch_related('amenities')[:6]
    
    serializer = BnBAccommodationListSerializer(accommodations, many=True, context={'request': request})
    return Response(serializer.data)

@api_view(['POST'])
def bnb_accommodation_review_create(request, accommodation_id):
    """Create a review for an accommodation"""
    try:
        accommodation = Accommodation.objects.get(id=accommodation_id)
    except Accommodation.DoesNotExist:
        return Response({'error': 'Accommodation not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = BnBReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(accommodation=accommodation)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
