"""
Tour-specific API views for the home-tour page.
These views provide endpoints for tour-related data.
"""

from rest_framework import viewsets, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q, Avg

from .models import (
    TourHeroSlide, TourDestination, TourCategory, TourAboutSection,
    TourGallery, TourGuideProfile, TourService, TourTestimonial, Tour, TourOffer
)

from .serializers import (
    TourHeroSlideSerializer, TourDestinationSerializer, TourCategorySerializer,
    TourAboutSectionSerializer, TourGallerySerializer, TourGuideProfileSerializer,
    TourServiceSerializer, TourTestimonialSerializer, TourSerializer, TourListSerializer,
    TourOfferSerializer, TourOfferListSerializer
)


class TourHeroSlideViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Hero Slides"""
    queryset = TourHeroSlide.objects.filter(is_active=True).order_by('order')
    serializer_class = TourHeroSlideSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def active_slides(self, request):
        """Get all active slides ordered by display order"""
        slides = self.get_queryset()
        serializer = self.get_serializer(slides, many=True)
        return Response(serializer.data)


class TourDestinationViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Destinations"""
    queryset = TourDestination.objects.filter(is_active=True)
    serializer_class = TourDestinationSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['country', 'city', 'featured']
    search_fields = ['name', 'description', 'city', 'country']
    ordering_fields = ['name', 'starting_price', 'tour_count', 'created_at', 'order']
    ordering = ['order', 'name']
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured destinations"""
        featured_destinations = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(featured_destinations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def popular(self, request):
        """Get destinations with highest tour count"""
        popular_destinations = self.get_queryset().order_by('-tour_count')[:6]
        serializer = self.get_serializer(popular_destinations, many=True)
        return Response(serializer.data)


class TourCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Categories"""
    queryset = TourCategory.objects.filter(is_active=True).order_by('order')
    serializer_class = TourCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'order', 'created_at']
    ordering = ['order', 'name']
    
    @action(detail=False, methods=['get'])
    def with_tours(self, request):
        """Get categories that have active tours"""
        from django.db.models import Count
        categories_with_tours = self.get_queryset().annotate(
            tour_count=Count('tour', filter=Q(tour__is_active=True))
        ).filter(tour_count__gt=0)
        
        serializer = self.get_serializer(categories_with_tours, many=True)
        return Response(serializer.data)


class TourAboutSectionView(generics.RetrieveAPIView):
    """Single view for Tour About Section (singleton model)"""
    queryset = TourAboutSection.objects.filter(is_active=True)
    serializer_class = TourAboutSectionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_object(self):
        """Get the first active about section"""
        return self.get_queryset().first()


class TourGalleryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Gallery"""
    queryset = TourGallery.objects.filter(is_active=True)
    serializer_class = TourGallerySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['destination', 'tour', 'featured']
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'order', 'created_at']
    ordering = ['order', '-created_at']
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured gallery images"""
        featured_images = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(featured_images, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_destination(self, request):
        """Get gallery images grouped by destination"""
        destination_id = request.query_params.get('destination_id')
        if destination_id:
            images = self.get_queryset().filter(destination_id=destination_id)
            serializer = self.get_serializer(images, many=True)
            return Response(serializer.data)
        return Response({"error": "destination_id parameter required"}, status=400)


class TourGuideProfileViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Guide Profiles"""
    queryset = TourGuideProfile.objects.filter(is_active=True)
    serializer_class = TourGuideProfileSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'bio', 'specialties', 'languages']
    ordering_fields = ['name', 'experience_years', 'order', 'created_at']
    ordering = ['order', 'name']
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured tour guides"""
        featured_guides = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(featured_guides, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_experience(self, request):
        """Get guides ordered by experience"""
        experienced_guides = self.get_queryset().order_by('-experience_years')
        serializer = self.get_serializer(experienced_guides, many=True)
        return Response(serializer.data)


class TourServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Services"""
    queryset = TourService.objects.filter(is_active=True).order_by('order')
    serializer_class = TourServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'description', 'features']
    ordering_fields = ['name', 'price', 'order', 'created_at']
    ordering = ['order', 'name']
    
    @action(detail=False, methods=['get'])
    def by_price_range(self, request):
        """Get services filtered by price range"""
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')
        
        queryset = self.get_queryset()
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
            
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class TourTestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Testimonials"""
    queryset = TourTestimonial.objects.filter(is_active=True).order_by('order')
    serializer_class = TourTestimonialSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['tour_taken', 'tour_destination', 'featured', 'rating']
    search_fields = ['customer_name', 'testimonial_text', 'tour_destination']
    ordering_fields = ['customer_name', 'rating', 'tour_date', 'order', 'created_at']
    ordering = ['order', '-created_at']
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured testimonials"""
        featured_testimonials = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(featured_testimonials, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def high_rated(self, request):
        """Get high-rated testimonials (4+ stars)"""
        high_rated_testimonials = self.get_queryset().filter(rating__gte=4)
        serializer = self.get_serializer(high_rated_testimonials, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Get recent testimonials"""
        from datetime import datetime, timedelta
        thirty_days_ago = datetime.now().date() - timedelta(days=30)
        recent_testimonials = self.get_queryset().filter(tour_date__gte=thirty_days_ago)
        serializer = self.get_serializer(recent_testimonials, many=True)
        return Response(serializer.data)


class TourPageDataView(generics.GenericAPIView):
    """
    Combined API view that returns all data needed for the tour page in a single request.
    This reduces the number of API calls from the frontend.
    """
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get(self, request):
        """Get all tour page data in one request"""
        data = {}
        
        # Hero slides
        hero_slides = TourHeroSlide.objects.filter(is_active=True).order_by('order')
        data['hero_slides'] = TourHeroSlideSerializer(
            hero_slides, many=True, context={'request': request}
        ).data
        
        # About section
        about_section = TourAboutSection.objects.filter(is_active=True).first()
        if about_section:
            data['about_section'] = TourAboutSectionSerializer(
                about_section, context={'request': request}
            ).data
        else:
            data['about_section'] = None
        
        # Featured destinations
        featured_destinations = TourDestination.objects.filter(
            is_active=True, featured=True
        ).order_by('order')[:6]
        data['featured_destinations'] = TourDestinationSerializer(
            featured_destinations, many=True, context={'request': request}
        ).data
        
        # Tour categories
        tour_categories = TourCategory.objects.filter(is_active=True).order_by('order')
        data['tour_categories'] = TourCategorySerializer(
            tour_categories, many=True, context={'request': request}
        ).data
        
        # Featured gallery
        featured_gallery = TourGallery.objects.filter(
            is_active=True, featured=True
        ).order_by('order')[:8]
        data['featured_gallery'] = TourGallerySerializer(
            featured_gallery, many=True, context={'request': request}
        ).data
        
        # Featured guides
        featured_guides = TourGuideProfile.objects.filter(
            is_active=True, featured=True
        ).order_by('order')[:4]
        data['featured_guides'] = TourGuideProfileSerializer(
            featured_guides, many=True, context={'request': request}
        ).data
        
        # Services
        services = TourService.objects.filter(is_active=True).order_by('order')[:6]
        data['services'] = TourServiceSerializer(
            services, many=True, context={'request': request}
        ).data
        
        # Featured testimonials
        featured_testimonials = TourTestimonial.objects.filter(
            is_active=True, featured=True
        ).order_by('order')[:6]
        data['featured_testimonials'] = TourTestimonialSerializer(
            featured_testimonials, many=True, context={'request': request}
        ).data
        
        # Popular tours (using existing Tour model)
        popular_tours = Tour.objects.filter(
            is_active=True, featured=True
        ).order_by('-rating', '-review_count')[:6]
        data['popular_tours'] = TourListSerializer(
            popular_tours, many=True, context={'request': request}
        ).data
        
        # Featured tour offers
        from django.utils import timezone
        featured_offers = TourOffer.objects.filter(
            is_active=True, featured=True
        ).filter(
            Q(offer_expires_at__isnull=True) | 
            Q(offer_expires_at__gt=timezone.now())
        ).order_by('order')[:6]
        data['featured_offers'] = TourOfferListSerializer(
            featured_offers, many=True, context={'request': request}
        ).data
        
        # Statistics for counters
        data['statistics'] = {
            'total_destinations': TourDestination.objects.filter(is_active=True).count(),
            'total_tours': Tour.objects.filter(is_active=True).count(),
            'total_guides': TourGuideProfile.objects.filter(is_active=True).count(),
            'total_testimonials': TourTestimonial.objects.filter(is_active=True).count(),
            'average_rating': Tour.objects.filter(is_active=True).aggregate(
                avg_rating=Avg('rating')
            )['avg_rating'] or 0,
        }
        
        return Response(data)


# Search and Filter View for Tours
class TourSearchView(generics.ListAPIView):
    """
    Advanced search view for tours with multiple filters
    """
    serializer_class = TourListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['tour_type', 'difficulty_level', 'featured']
    search_fields = ['name', 'description', 'destinations__name']
    ordering_fields = ['name', 'price', 'duration_days', 'rating', 'created_at']
    ordering = ['-featured', '-rating', 'name']
    
    def get_queryset(self):
        """
        Filter tours based on query parameters
        """
        queryset = Tour.objects.filter(is_active=True)
        
        # Price range filtering
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        # Duration filtering
        min_days = self.request.query_params.get('min_days')
        max_days = self.request.query_params.get('max_days')
        if min_days:
            queryset = queryset.filter(duration_days__gte=min_days)
        if max_days:
            queryset = queryset.filter(duration_days__lte=max_days)
        
        # Group size filtering
        group_size = self.request.query_params.get('group_size')
        if group_size:
            queryset = queryset.filter(max_group_size__gte=group_size)
        
        # Destination filtering
        destination_id = self.request.query_params.get('destination')
        if destination_id:
            queryset = queryset.filter(destinations__id=destination_id)
        
        return queryset.distinct()


class TourOfferViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Tour Offers - Special deals and discount offers"""
    queryset = TourOffer.objects.filter(is_active=True).order_by('order', '-featured')
    serializer_class = TourOfferSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['featured', 'related_tour', 'related_destination']
    search_fields = ['title', 'subtitle', 'main_title', 'description']
    ordering_fields = ['title', 'price', 'discount_percentage', 'offer_expires_at', 'order', 'created_at']
    ordering = ['order', '-featured', '-created_at']
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action"""
        if self.action == 'list':
            return TourOfferListSerializer
        return TourOfferSerializer
    
    def get_queryset(self):
        """Filter offers based on various criteria"""
        queryset = super().get_queryset()
        
        # Exclude expired offers by default unless explicitly requested
        exclude_expired = self.request.query_params.get('exclude_expired', 'true').lower() == 'true'
        if exclude_expired:
            from django.utils import timezone
            queryset = queryset.filter(
                Q(offer_expires_at__isnull=True) | 
                Q(offer_expires_at__gt=timezone.now())
            )
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured offers only"""
        featured_offers = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(featured_offers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get all active non-expired offers"""
        from django.utils import timezone
        active_offers = self.get_queryset().filter(
            Q(offer_expires_at__isnull=True) | 
            Q(offer_expires_at__gt=timezone.now())
        )
        serializer = self.get_serializer(active_offers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def expiring_soon(self, request):
        """Get offers expiring within the next 7 days"""
        from django.utils import timezone
        from datetime import timedelta
        
        seven_days_from_now = timezone.now() + timedelta(days=7)
        expiring_offers = self.get_queryset().filter(
            offer_expires_at__lte=seven_days_from_now,
            offer_expires_at__gt=timezone.now()
        )
        serializer = self.get_serializer(expiring_offers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_discount(self, request):
        """Get offers ordered by discount percentage (highest first)"""
        discount_offers = self.get_queryset().filter(
            discount_percentage__isnull=False
        ).order_by('-discount_percentage')
        serializer = self.get_serializer(discount_offers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_destination(self, request):
        """Get offers for a specific destination"""
        destination_id = request.query_params.get('destination_id')
        if destination_id:
            destination_offers = self.get_queryset().filter(
                related_destination_id=destination_id
            )
            serializer = self.get_serializer(destination_offers, many=True)
            return Response(serializer.data)
        return Response({"error": "destination_id parameter required"}, status=400)
    
    @action(detail=False, methods=['get'])
    def by_tour(self, request):
        """Get offers for a specific tour"""
        tour_id = request.query_params.get('tour_id')
        if tour_id:
            tour_offers = self.get_queryset().filter(
                related_tour_id=tour_id
            )
            serializer = self.get_serializer(tour_offers, many=True)
            return Response(serializer.data)
        return Response({"error": "tour_id parameter required"}, status=400)
