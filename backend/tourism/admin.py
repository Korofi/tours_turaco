from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Category, Destination, DestinationImage, Tour, TourType, Activity, Resort, TourGuide,
    Service, ShopItem, Blog, Gallery, Pricing, FAQ, Contact, Review,
    HeroSlide, AboutSection, Counter, Testimonial, BrandLogo, NewsletterSubscription,
    SocialMediaLink, SocialMediaPost, ServiceType, AccommodationLocation, CarType, 
    PackageType, SiteSettings, Navigation, AccommodationType, Amenity, Accommodation, 
    AccommodationImage, AccommodationBooking, AirbnbHeroSlide, AirbnbAboutSection,
    AirbnbPropertySection, AirbnbExploreSection, AirbnbTeamSection, AirbnbTeamMember,
    AirbnbTestimonialSection, AirbnbContactSection, AirbnbTestimonial, AirbnbBlogSection, AirbnbBlogPost, AirbnbAccommodation,
    # AirTicket models
    AirTicketHeroSlide, AirTicketSubHeroSlide, AirTicketDestination, AirTicketCategory, AirTicketAboutSection,
    AirTicketTourSection, AirTicketTour, AirTicketGallery, AirTicketAgent, AirTicketService, AirTicketContact,
    AirTicketTestimonial, AirTicketBrand, AirTicketBlogPost,
    # Tour models
    # Flight models
    Airline, FlightBanner, FlightDestination, FlightService, FlightStats, FlightOffer,
    TourHeroSlide, TourDestination, TourCategory, TourAboutSection, TourGallery,
    TourGuideProfile, TourService, TourTestimonial, TourOffer, AboutPage,
    # Car Hire models
    CarHireBanner, CarHireCompany, CarHireLocation, CarHireOffer, CarHireService, CarHireStats,
    # New Car Hire models
    CarCategory, CarFeature, CarRentalLocation, CarRentalCompany, CarHire,
    CarHireBooking, CarHireBookingExtra, CarHireImage, CarHireReview,
    CarHireHeroSlide, CarHireAboutSection,
    # BnB Air models
    BnBProperty, BnBBooking, BnBReview, BnBAvailabilityCalendar, BnBAnalytics,
    # Hotel Banner models
    HotelBanner, HotelService, HotelStats,
)


class DestinationImageInline(admin.TabularInline):
    model = DestinationImage
    extra = 1
    fields = ('image', 'caption', 'is_featured', 'order')


class TourGalleryInline(admin.TabularInline):
    model = TourGallery
    extra = 1
    fields = ('title', 'image', 'description', 'featured', 'order')
    readonly_fields = ('created_at',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(TourType)
class TourTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_display', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order', 'is_active')
    ordering = ('order', 'name')
    
    def color_display(self, obj):
        if obj.color:
            return format_html(
                '<div style="width: 30px; height: 20px; background-color: {}; border: 1px solid #ccc; display: inline-block;"></div> {}',
                obj.color, obj.color
            )
        return '-'
    color_display.short_description = 'Color'
    color_display.admin_order_field = 'color'

    readonly_fields = ('created_at', 'updated_at')


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'country', 'city', 'price', 'rating', 'featured', 'is_active')
    list_filter = ('category', 'country', 'difficulty', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'country', 'city')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ()
    inlines = [DestinationImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'short_description', 'featured')
        }),
        ('Location', {
            'fields': ('country', 'city', 'address', 'latitude', 'longitude')
        }),
        ('Images', {
            'fields': ('main_image', 'hero_image')
        }),
        ('Basic Details', {
            'fields': ('description', 'price', 'difficulty', 'duration_days', 'max_group_size', 'min_age')
        }),
        ('Detail Page Content', {
            'fields': ('overview', 'highlights', 'what_to_expect', 'what_to_bring', 'important_notes'),
            'classes': ('collapse',)
        }),
        ('Travel Information', {
            'fields': ('best_time_to_visit', 'transportation', 'accommodation_info'),
            'classes': ('collapse',)
        }),
        ('Local Information', {
            'fields': ('local_cuisine', 'local_culture'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Statistics', {
            'fields': ('rating', 'review_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('name', 'tour_type', 'price', 'duration_days', 'rating', 'featured', 'is_active')
    list_filter = ('tour_type', 'difficulty_level', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'departure_location')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ('destinations',)
    inlines = [TourGalleryInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'tour_type', 'short_description')
        }),
        ('Images', {
            'fields': ('main_image', 'hero_image')
        }),
        ('Basic Details', {
            'fields': ('description', 'destinations', 'price', 'duration_days', 'duration_nights')
        }),
        ('Group Settings', {
            'fields': ('max_group_size', 'min_group_size', 'difficulty_level')
        }),
        ('Tour Logistics', {
            'fields': ('departure_location', 'return_location', 'departure_time', 'return_time', 'meeting_point')
        }),
        ('Tour Information', {
            'fields': ('includes', 'excludes', 'itinerary')
        }),
        ('Detail Page Content', {
            'fields': ('overview', 'highlights', 'what_to_expect', 'what_to_bring'),
            'classes': ('collapse',)
        }),
        ('Requirements & Safety', {
            'fields': ('physical_requirements', 'age_restrictions', 'safety_information'),
            'classes': ('collapse',)
        }),
        ('Policies', {
            'fields': ('cancellation_policy',),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('featured', 'is_active')
        }),
        ('Statistics', {
            'fields': ('rating', 'review_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('name', 'activity_type', 'price', 'duration_hours', 'rating', 'featured', 'is_active')
    list_filter = ('activity_type', 'difficulty_level', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ('destinations',)


@admin.register(Resort)
class ResortAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'star_rating', 'price_per_night', 'total_rooms', 'rating', 'featured', 'is_active')
    list_filter = ('destination', 'star_rating', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'address')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')


@admin.register(TourGuide)
class TourGuideAdmin(admin.ModelAdmin):
    list_display = ('get_full_name', 'experience_years', 'hourly_rate', 'daily_rate', 'rating', 'is_active')
    list_filter = ('experience_years', 'is_active', 'created_at')
    search_fields = ('first_name', 'last_name', 'bio', 'contact_email')
    prepopulated_fields = {'slug': ('first_name', 'last_name')}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ('specializations', 'destinations')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_type', 'price', 'duration', 'rating', 'featured', 'is_active')
    list_filter = ('service_type', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ('available_destinations',)


@admin.register(ShopItem)
class ShopItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'item_type', 'price', 'discount_price', 'stock_quantity', 'featured', 'is_active')
    list_filter = ('category', 'item_type', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'sku')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'item_type', 'short_description')
        }),
        ('Product Details', {
            'fields': ('description', 'main_image', 'price', 'discount_price', 'stock_quantity', 'sku')
        }),
        ('Physical Properties', {
            'fields': ('weight', 'dimensions', 'material'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('featured', 'is_active')
        }),
        ('Statistics', {
            'fields': ('rating', 'review_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'is_published', 'featured', 'views_count', 'published_at')
    list_filter = ('category', 'author', 'is_published', 'featured', 'created_at')
    search_fields = ('title', 'content', 'tags')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at', 'views_count')
    filter_horizontal = ('related_destinations', 'related_tours')
    date_hierarchy = 'published_at'


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'destination', 'photographer', 'featured', 'order', 'is_active')
    list_filter = ('category', 'destination', 'featured', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'photographer')
    readonly_fields = ('created_at',)


@admin.register(Pricing)
class PricingAdmin(admin.ModelAdmin):
    list_display = ('name', 'plan_type', 'price', 'duration', 'popular', 'is_active')
    list_filter = ('plan_type', 'popular', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order', 'is_active')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('question', 'answer')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"
    
    actions = [mark_as_read]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('reviewer_name', 'content_type', 'rating', 'title', 'is_approved', 'created_at')
    list_filter = ('content_type', 'rating', 'is_approved', 'created_at')
    search_fields = ('reviewer_name', 'title', 'comment')
    readonly_fields = ('created_at',)
    
    def approve_reviews(self, request, queryset):
        queryset.update(is_approved=True)
    approve_reviews.short_description = "Approve selected reviews"
    
    actions = [approve_reviews]


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description', 'background_image')
        }),
        ('Buttons', {
            'fields': ('primary_button_text', 'primary_button_link', 'secondary_button_text', 'secondary_button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    class Meta:
        verbose_name = "Slider"
        verbose_name_plural = "Slider"


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Basic Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Images', {
            'fields': ('image1', 'image2', 'image3')
        }),
        ('Features', {
            'fields': ('feature1_icon', 'feature1_title', 'feature1_description',
                      'feature2_icon', 'feature2_title', 'feature2_description')
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        })
    )


@admin.register(Counter)
class CounterAdmin(admin.ModelAdmin):
    list_display = ('title', 'get_display_count', 'order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title',)
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('reviewer_name', 'reviewer_title', 'rating', 'related_destination', 'featured', 'is_active')
    list_filter = ('rating', 'featured', 'is_active', 'related_destination', 'created_at')
    search_fields = ('reviewer_name', 'testimonial_text')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Reviewer Information', {
            'fields': ('reviewer_name', 'reviewer_title', 'reviewer_image')
        }),
        ('Testimonial', {
            'fields': ('testimonial_text', 'rating')
        }),
        ('Related Content', {
            'fields': ('related_destination', 'related_tour')
        }),
        ('Display Settings', {
            'fields': ('featured', 'order', 'is_active')
        })
    )


@admin.register(BrandLogo)
class BrandLogoAdmin(admin.ModelAdmin):
    list_display = ('name', 'website_url', 'order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)
    ordering = ('order',)


@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'subscribed_at', 'unsubscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)
    readonly_fields = ('subscribed_at', 'unsubscribed_at')
    
    def unsubscribe_users(self, request, queryset):
        from django.utils import timezone
        queryset.update(is_active=False, unsubscribed_at=timezone.now())
    unsubscribe_users.short_description = "Unsubscribe selected users"
    
    actions = [unsubscribe_users]


@admin.register(SocialMediaLink)
class SocialMediaLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'platform', 'icon_class', 'order', 'is_active', 'created_at')
    list_filter = ('platform', 'is_active', 'created_at')
    search_fields = ('name', 'url')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')
    list_editable = ('order', 'is_active')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'platform', 'url')
        }),
        ('Display Settings', {
            'fields': ('icon_class', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def save_model(self, request, obj, form, change):
        # The model's save method will auto-set icon_class if not provided
        super().save_model(request, obj, form, change)


@admin.register(SocialMediaPost)
class SocialMediaPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'platform', 'is_featured', 'order', 'is_active', 'posted_date')
    list_filter = ('platform', 'is_featured', 'is_active', 'posted_date', 'created_at')
    search_fields = ('title', 'post_url')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-is_featured', 'order', '-posted_date')
    list_editable = ('is_featured', 'order', 'is_active')
    date_hierarchy = 'posted_date'
    
    fieldsets = (
        ('Post Information', {
            'fields': ('title', 'platform', 'post_url', 'posted_date')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Display Settings', {
            'fields': ('is_featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'icon_class', 'description')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AccommodationLocation)
class AccommodationLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'destination', 'star_rating', 'price_range', 'order', 'is_active')
    list_filter = ('destination', 'star_rating', 'is_active', 'created_at')
    search_fields = ('name', 'location', 'description')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'location', 'destination', 'star_rating')
        }),
        ('Details', {
            'fields': ('description', 'image', 'price_range')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(CarType)
class CarTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'passenger_capacity', 'luggage_capacity', 'fuel_type', 'transmission', 'order', 'is_active')
    list_filter = ('fuel_type', 'transmission', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'typical_models')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'icon_class')
        }),
        ('Car Specifications', {
            'fields': ('passenger_capacity', 'luggage_capacity', 'fuel_type', 'transmission')
        }),
        ('Details', {
            'fields': ('features', 'typical_models')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(PackageType)
class PackageTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'target_audience', 'typical_duration', 'min_group_size', 'max_group_size', 'order', 'is_active')
    list_filter = ('target_audience', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'target_audience')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'icon_class')
        }),
        ('Package Details', {
            'fields': ('target_audience', 'typical_duration', 'min_group_size', 'max_group_size')
        }),
        ('Content', {
            'fields': ('includes', 'highlights')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Site Identity', {
            'fields': ('site_name', 'site_tagline', 'site_description', 'logo', 'footer_logo', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('contact_phone_1', 'contact_phone_2', 'contact_email_1', 'contact_email_2', 'contact_address', 'business_hours')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'linkedin_url', 'whatsapp_url', 'youtube_url')
        }),
        ('Newsletter', {
            'fields': ('newsletter_title', 'newsletter_description')
        }),
        ('Footer', {
            'fields': ('footer_about_text', 'footer_copyright')
        }),
        ('SEO Settings', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        # Only allow one site settings instance
        return not SiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion of site settings
        return False


@admin.register(Navigation)
class NavigationAdmin(admin.ModelAdmin):
    list_display = ('title', 'parent', 'link_type', 'url', 'order', 'is_active', 'highlight')
    list_filter = ('link_type', 'is_active', 'highlight', 'parent', 'created_at')
    search_fields = ('title', 'url', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'title')
    list_editable = ('order', 'is_active')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'parent')
        }),
        ('Link Settings', {
            'fields': ('link_type', 'url', 'open_in_new_tab')
        }),
        ('Styling', {
            'fields': ('icon_class', 'css_class')
        }),
        ('Display Options', {
            'fields': ('order', 'is_active', 'highlight')
        }),
        ('Badge Settings', {
            'fields': ('show_badge', 'badge_text'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('parent')
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "parent":
            # Only show parent navigation items (no nesting beyond one level)
            kwargs["queryset"] = Navigation.objects.filter(parent__isnull=True)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


# Airbnb Models Admin

class AccommodationImageInline(admin.TabularInline):
    model = AccommodationImage
    extra = 1
    fields = ('image', 'caption', 'room_type', 'order')
    readonly_fields = ('created_at',)


@admin.register(AccommodationType)
class AccommodationTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'icon_class')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class', 'category', 'order', 'is_active')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at',)
    ordering = ('category', 'order', 'name')
    list_editable = ('order', 'is_active')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'icon_class')
        }),
        ('Categorization', {
            'fields': ('category',)
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(Accommodation)
class AccommodationAdmin(admin.ModelAdmin):
    list_display = ('name', 'accommodation_type', 'destination', 'price_per_night', 'max_guests', 'bedrooms', 'rating', 'is_active')
    list_filter = ('accommodation_type', 'destination', 'bedrooms', 'bathrooms', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'address', 'host_name')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'rating', 'review_count')
    filter_horizontal = ('amenities',)
    inlines = [AccommodationImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'accommodation_type', 'description', 'short_description')
        }),
        ('Location', {
            'fields': ('destination', 'address', 'neighborhood', 'latitude', 'longitude')
        }),
        ('Property Details', {
            'fields': ('bedrooms', 'bathrooms', 'beds', 'max_guests', 'property_size')
        }),
        ('Pricing', {
            'fields': ('price_per_night', 'cleaning_fee', 'service_fee_percentage', 'security_deposit')
        }),
        ('Host Information', {
            'fields': ('host_name', 'host_image', 'host_bio', 'host_response_rate', 'host_response_time', 'host_verified')
        }),
        ('Booking Rules', {
            'fields': ('min_nights', 'max_nights', 'check_in_time_start', 'check_in_time_end', 'check_out_time', 'instant_book')
        }),
        ('Features & Amenities', {
            'fields': ('amenities',)
        }),
        ('Policies', {
            'fields': ('house_rules', 'cancellation_policy', 'additional_info')
        }),
        ('Media', {
            'fields': ('main_image',)
        }),
        ('Settings', {
            'fields': ('verified', 'featured', 'is_active')
        }),
        ('Statistics', {
            'fields': ('rating', 'review_count', 'booking_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('accommodation_type', 'destination')


@admin.register(AccommodationBooking)
class AccommodationBookingAdmin(admin.ModelAdmin):
    list_display = ('booking_reference', 'accommodation', 'guest_name', 'check_in', 'check_out', 'total_price', 'status')
    list_filter = ('status', 'check_in', 'check_out', 'created_at')
    search_fields = ('booking_reference', 'guest_name', 'guest_email', 'accommodation__name')
    readonly_fields = ('booking_reference', 'created_at', 'updated_at')
    date_hierarchy = 'check_in'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking_reference', 'accommodation', 'status')
        }),
        ('Guest Information', {
            'fields': ('guest_name', 'guest_email', 'guest_phone', 'guest_count', 'adults', 'children')
        }),
        ('Stay Details', {
            'fields': ('check_in', 'check_out', 'nights')
        }),
        ('Pricing', {
            'fields': ('base_price', 'cleaning_fee', 'service_fee', 'security_deposit', 'total_price')
        }),
        ('Additional Information', {
            'fields': ('special_requests', 'host_notes', 'admin_notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('accommodation', 'accommodation__accommodation_type')
    
    def save_model(self, request, obj, form, change):
        if not obj.booking_reference:
            obj.save()  # This will trigger the save method to generate booking_reference
        super().save_model(request, obj, form, change)
    
    actions = ['mark_as_confirmed', 'mark_as_cancelled']
    
    def mark_as_confirmed(self, request, queryset):
        queryset.update(status='confirmed')
    mark_as_confirmed.short_description = "Mark selected bookings as confirmed"
    
    def mark_as_cancelled(self, request, queryset):
        queryset.update(status='cancelled')
    mark_as_cancelled.short_description = "Mark selected bookings as cancelled"


# Airbnb Page Specific Models Admin
@admin.register(AirbnbHeroSlide)
class AirbnbHeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle')
    ordering = ('order', 'id')
    list_editable = ('order', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'background_image')
        }),
        ('Buttons', {
            'fields': ('primary_button_text', 'primary_button_link', 'secondary_button_text', 'secondary_button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirbnbAboutSection)
class AirbnbAboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'subtitle', 'description')
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Main Content', {
            'fields': ('subtitle', 'title', 'description', 'image1', 'image2', 'video_url')
        }),
        ('Features', {
            'fields': (
                ('feature1_icon', 'feature1_title'),
                'feature1_description',
                ('feature2_icon', 'feature2_title'),
                'feature2_description',
                ('feature3_icon', 'feature3_title'),
                'feature3_description'
            )
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        # Only allow one instance
        return not AirbnbAboutSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion
        return False


@admin.register(AirbnbPropertySection)
class AirbnbPropertySectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Images', {
            'fields': ('background_image', 'section_image')
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        return not AirbnbPropertySection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbExploreSection)
class AirbnbExploreSectionAdmin(admin.ModelAdmin):
    list_display = ['subtitle', 'title', 'is_active', 'updated_at']
    list_filter = ['is_active', 'updated_at']
    search_fields = ['subtitle', 'title', 'description']
    readonly_fields = ('updated_at',)
    fieldsets = [
        ('Content', {
            'fields': ['subtitle', 'title', 'description']
        }),
        ('Gallery Images', {
            'fields': [
                'gallery_image_1', 'gallery_image_2', 'gallery_image_3', 'gallery_image_4',
                'gallery_image_5', 'gallery_image_6', 'gallery_image_7', 'gallery_image_8'
            ],
            'description': 'Upload up to 8 images for the Explore section gallery'
        }),
        ('Settings', {
            'fields': ['is_active']
        })
    ]

    def has_add_permission(self, request):
        return not AirbnbExploreSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbTeamSection)
class AirbnbTeamSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        return not AirbnbTeamSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbTeamMember)
class AirbnbTeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'experience_years', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('position', 'featured', 'is_active', 'experience_years', 'created_at')
    search_fields = ('name', 'position', 'bio', 'specialties', 'languages')
    list_editable = ('featured', 'order', 'is_active')
    ordering = ('-featured', 'order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'position', 'bio', 'image')
        }),
        ('Professional Details', {
            'fields': ('experience_years', 'specialties', 'languages')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Social Media Links', {
            'fields': ('facebook_url', 'twitter_url', 'linkedin_url', 'youtube_url', 'instagram_url'),
            'classes': ('collapse',)
        }),
        ('Display Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request)
    
    actions = ['mark_as_featured', 'mark_as_not_featured']
    
    def mark_as_featured(self, request, queryset):
        queryset.update(featured=True)
    mark_as_featured.short_description = "Mark selected team members as featured"
    
    def mark_as_not_featured(self, request, queryset):
        queryset.update(featured=False)
    mark_as_not_featured.short_description = "Remove featured status from selected team members"


@admin.register(AirbnbContactSection)
class AirbnbContactSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'phone', 'email', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description', 'contact_image')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'address')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        return not AirbnbContactSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbTestimonialSection)
class AirbnbTestimonialSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        return not AirbnbTestimonialSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbTestimonial)
class AirbnbTestimonialAdmin(admin.ModelAdmin):
    list_display = ('reviewer_name', 'reviewer_title', 'rating', 'property_stayed', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('rating', 'featured', 'is_active', 'stay_date', 'created_at')
    search_fields = ('reviewer_name', 'property_stayed', 'testimonial_text')
    ordering = ('-featured', 'order', '-created_at')
    list_editable = ('featured', 'order', 'is_active')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Reviewer Information', {
            'fields': ('reviewer_name', 'reviewer_title', 'reviewer_image')
        }),
        ('Testimonial Content', {
            'fields': ('testimonial_text', 'rating')
        }),
        ('Stay Information', {
            'fields': ('property_stayed', 'stay_date')
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    actions = ['mark_as_featured', 'mark_as_not_featured', 'activate_testimonials', 'deactivate_testimonials']
    
    def mark_as_featured(self, request, queryset):
        queryset.update(featured=True)
    mark_as_featured.short_description = "Mark selected testimonials as featured"
    
    def mark_as_not_featured(self, request, queryset):
        queryset.update(featured=False)
    mark_as_not_featured.short_description = "Remove featured status from selected testimonials"
    
    def activate_testimonials(self, request, queryset):
        queryset.update(is_active=True)
    activate_testimonials.short_description = "Activate selected testimonials"
    
    def deactivate_testimonials(self, request, queryset):
        queryset.update(is_active=False)
    deactivate_testimonials.short_description = "Deactivate selected testimonials"


@admin.register(AirbnbBlogSection)
class AirbnbBlogSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )

    def has_add_permission(self, request):
        return not AirbnbBlogSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirbnbBlogPost)
class AirbnbBlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'featured', 'is_published', 'views_count', 'published_at')
    list_filter = ('category', 'featured', 'is_published', 'published_at', 'created_at')
    search_fields = ('title', 'excerpt', 'content', 'tags')
    ordering = ('-featured', '-published_at')
    list_editable = ('featured', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    readonly_fields = ('views_count', 'published_at', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'featured_image')
        }),
        ('Metadata', {
            'fields': ('author', 'category', 'tags')
        }),
        ('Settings', {
            'fields': ('featured', 'is_published')
        }),
        ('Statistics', {
            'fields': ('views_count', 'published_at', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(AirbnbAccommodation)
class AirbnbAccommodationAdmin(admin.ModelAdmin):
    list_display = ('name', 'property_type', 'price_per_night', 'rating', 'review_count', 'featured', 'is_active', 'created_at')
    list_filter = ('property_type', 'featured', 'is_active', 'rating', 'created_at')
    search_fields = ('name', 'short_description', 'description', 'host_name')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('featured', 'is_active', 'price_per_night')
    ordering = ('-featured', '-rating', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'property_type', 'description', 'short_description')
        }),
        ('Property Details', {
            'fields': ('bedrooms', 'bathrooms', 'max_guests')
        }),
        ('Images', {
            'fields': ('main_image',)
        }),
        ('Pricing', {
            'fields': ('price_per_night',)
        }),
        ('Host Information', {
            'fields': ('host_name',)
        }),
        ('Statistics', {
            'fields': ('rating', 'review_count')
        }),
        ('Settings', {
            'fields': ('featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


# AirTicket Models Admin Registration

@admin.register(AirTicketHeroSlide)
class AirTicketHeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    list_editable = ('order', 'is_active')
    ordering = ('order', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description')
        }),
        ('Media', {
            'fields': ('slide_type', 'background_image', 'background_video')
        }),
        ('Call to Action', {
            'fields': ('primary_button_text', 'primary_button_link', 'secondary_button_text', 'secondary_button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketSubHeroSlide)
class AirTicketSubHeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('order', 'is_active')
    ordering = ('order', 'id')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Advertisement Content', {
            'fields': ('title', 'description', 'image')
        }),
        ('Link Configuration', {
            'fields': ('link_url', 'link_text')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketDestination)
class AirTicketDestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'country', 'airport_code', 'destination_type', 'featured', 'is_active', 'created_at')
    list_filter = ('country', 'destination_type', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'city', 'country', 'airport_code', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('featured', 'is_active')
    ordering = ('-featured', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'city', 'country', 'airport_code')
        }),
        ('Description', {
            'fields': ('description', 'short_description')
        }),
        ('Flight Information', {
            'fields': ('destination_type', 'average_flight_time', 'starting_price')
        }),
        ('Additional Info', {
            'fields': ('best_time_to_visit', 'popular_airlines')
        }),
        ('Media', {
            'fields': ('main_image',)
        }),
        ('Settings', {
            'fields': ('featured', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketCategory)
class AirTicketCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'short_description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order', 'is_active')
    ordering = ('order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'short_description')
        }),
        ('Pricing', {
            'fields': ('price_range',)
        }),
        ('Features', {
            'fields': ('features',)
        }),
        ('Media', {
            'fields': ('icon_class', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketAboutSection)
class AirTicketAboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Images', {
            'fields': ('image1', 'image2', 'video_url')
        }),
        ('Features', {
            'fields': (
                'feature1_icon', 'feature1_title', 'feature1_description',
                'feature2_icon', 'feature2_title', 'feature2_description',
                'feature3_icon', 'feature3_title', 'feature3_description'
            )
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        return not AirTicketAboutSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirTicketTourSection)
class AirTicketTourSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Section Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Background', {
            'fields': ('background_image',)
        }),
        ('Tab Configuration', {
            'fields': (
                'show_tour_packages', 'tour_tab_label',
                'show_hotels', 'hotel_tab_label', 
                'show_transport', 'transport_tab_label'
            )
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        return not AirTicketTourSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirTicketTour)
class AirTicketTourAdmin(admin.ModelAdmin):
    list_display = ('name', 'tour_type', 'price', 'duration_days', 'featured', 'is_active', 'created_at')
    list_filter = ('tour_type', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'short_description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('featured', 'is_active', 'price')
    ordering = ('-featured', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('destinations',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'short_description')
        }),
        ('Tour Details', {
            'fields': ('destinations', 'tour_type', 'price', 'duration_days', 'max_passengers')
        }),
        ('Package Info', {
            'fields': ('includes', 'excludes')
        }),
        ('Media', {
            'fields': ('main_image',)
        }),
        ('Settings', {
            'fields': ('featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketGallery)
class AirTicketGalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('destination', 'featured', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('featured', 'order', 'is_active')
    ordering = ('order', '-created_at')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description')
        }),
        ('Association', {
            'fields': ('destination',)
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketAgent)
class AirTicketAgentAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'experience_years', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('featured', 'is_active', 'created_at')
    search_fields = ('name', 'position', 'bio', 'email', 'specialties')
    list_editable = ('featured', 'order', 'is_active')
    ordering = ('-featured', 'order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'bio', 'image')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Professional Details', {
            'fields': ('experience_years', 'specialties', 'languages')
        }),
        ('Social Media', {
            'fields': ('linkedin_url', 'twitter_url', 'facebook_url')
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketService)
class AirTicketServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'short_description')
    list_editable = ('order', 'is_active')
    ordering = ('order', 'name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'short_description')
        }),
        ('Service Details', {
            'fields': ('features', 'price')
        }),
        ('Media', {
            'fields': ('icon_class', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketContact)
class AirTicketContactAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'phone', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description')
        }),
        ('Contact Details', {
            'fields': ('address', 'phone', 'email', 'office_hours')
        }),
        ('Media', {
            'fields': ('contact_image',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        return not AirTicketContact.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AirTicketTestimonial)
class AirTicketTestimonialAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'rating', 'featured', 'is_active', 'created_at')
    list_filter = ('rating', 'featured', 'is_active', 'created_at')
    search_fields = ('customer_name', 'testimonial_text')
    list_editable = ('featured', 'is_active')
    ordering = ('-featured', '-rating', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('customer_name', 'customer_title', 'customer_image')
        }),
        ('Testimonial', {
            'fields': ('testimonial_text', 'rating')
        }),
        ('Trip Details', {
            'fields': ('trip_destination', 'trip_date')
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketBrand)
class AirTicketBrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand_type', 'order', 'is_active', 'created_at')
    list_filter = ('brand_type', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    list_editable = ('order', 'is_active')
    ordering = ('order', 'name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Brand Information', {
            'fields': ('name', 'description', 'logo_image', 'website_url')
        }),
        ('Brand Details', {
            'fields': ('brand_type',)
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(AirTicketBlogPost)
class AirTicketBlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'featured', 'is_published', 'views_count', 'published_at')
    list_filter = ('featured', 'is_published', 'published_at', 'created_at')
    search_fields = ('title', 'excerpt', 'content', 'tags')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('featured', 'is_published')
    ordering = ('-featured', '-published_at')
    readonly_fields = ('views_count', 'published_at', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'featured_image')
        }),
        ('Metadata', {
            'fields': ('author', 'tags')
        }),
        ('Settings', {
            'fields': ('featured', 'is_published')
        }),
        ('Statistics', {
            'fields': ('views_count', 'published_at', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


# Tour Models Admin Registration

@admin.register(TourHeroSlide)
class TourHeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'slide_type', 'order', 'is_active', 'created_at')
    list_filter = ('slide_type', 'is_active', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    list_editable = ('order', 'is_active')
    ordering = ('order', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description')
        }),
        ('Media', {
            'fields': ('slide_type', 'background_image', 'background_video')
        }),
        ('Call to Action', {
            'fields': ('primary_button_text', 'primary_button_link', 'secondary_button_text', 'secondary_button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(TourDestination)
class TourDestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'country', 'starting_price', 'tour_count', 'featured', 'is_active')
    list_filter = ('country', 'featured', 'is_active', 'created_at')
    search_fields = ('name', 'city', 'country', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('featured', 'is_active', 'starting_price')
    ordering = ('-featured', 'order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'city', 'country')
        }),
        ('Description', {
            'fields': ('description', 'short_description')
        }),
        ('Tour Information', {
            'fields': ('starting_price', 'tour_count')
        }),
        ('Additional Info', {
            'fields': ('best_time_to_visit', 'popular_activities')
        }),
        ('Media', {
            'fields': ('main_image',)
        }),
        ('Settings', {
            'fields': ('featured', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(TourCategory)
class TourCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_range', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'short_description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order', 'is_active')
    ordering = ('order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'short_description')
        }),
        ('Pricing', {
            'fields': ('price_range',)
        }),
        ('Features', {
            'fields': ('features',)
        }),
        ('Media', {
            'fields': ('icon_class', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(TourAboutSection)
class TourAboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    readonly_fields = ('updated_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description')
        }),
        ('Images', {
            'fields': ('image1', 'image2', 'image3', 'video_url')
        }),
        ('Features', {
            'fields': (
                'feature1_icon', 'feature1_title', 'feature1_description',
                'feature2_icon', 'feature2_title', 'feature2_description',
                'feature3_icon', 'feature3_title', 'feature3_description'
            )
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        return not TourAboutSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(TourGallery)
class TourGalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'tour', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('destination', 'tour', 'featured', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('featured', 'order', 'is_active')
    ordering = ('order', '-created_at')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description')
        }),
        ('Association', {
            'fields': ('destination', 'tour')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(TourGuideProfile)
class TourGuideProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'experience_years', 'featured', 'order', 'is_active', 'created_at')
    list_filter = ('featured', 'is_active', 'experience_years', 'created_at')
    search_fields = ('name', 'position', 'bio', 'email', 'specialties')
    list_editable = ('featured', 'order', 'is_active')
    ordering = ('-featured', 'order', 'name')
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('tour_categories',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'bio', 'image')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Professional Details', {
            'fields': ('experience_years', 'specialties', 'languages', 'tour_categories')
        }),
        ('Social Media', {
            'fields': ('linkedin_url', 'twitter_url', 'facebook_url', 'instagram_url')
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(TourService)
class TourServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'short_description')
    list_editable = ('order', 'is_active', 'price')
    ordering = ('order', 'name')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'short_description')
        }),
        ('Service Details', {
            'fields': ('features', 'price')
        }),
        ('Media', {
            'fields': ('icon_class', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(TourTestimonial)
class TourTestimonialAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'rating', 'tour_taken', 'featured', 'is_active', 'created_at')
    list_filter = ('rating', 'tour_taken', 'featured', 'is_active', 'created_at')
    search_fields = ('customer_name', 'testimonial_text', 'tour_destination')
    list_editable = ('featured', 'is_active')
    ordering = ('-featured', '-rating', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('customer_name', 'customer_title', 'customer_image')
        }),
        ('Testimonial', {
            'fields': ('testimonial_text', 'rating')
        }),
        ('Tour Details', {
            'fields': ('tour_taken', 'tour_destination', 'tour_date')
        }),
        ('Settings', {
            'fields': ('featured', 'order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(TourOffer)
class TourOfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'discount_percentage', 'is_active', 'featured', 'offer_expires_at')
    list_filter = ('is_active', 'featured', 'related_destination', 'related_tour', 'offer_expires_at', 'created_at')
    search_fields = ('title', 'subtitle', 'main_title', 'description')
    list_editable = ('is_active', 'featured')
    ordering = ('-featured', 'offer_expires_at', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Offer Information', {
            'fields': ('title', 'subtitle', 'main_title', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'original_price', 'discount_percentage')
        }),
        ('Countdown Timer', {
            'fields': ('offer_expires_at',)
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Related Content', {
            'fields': ('related_tour', 'related_destination')
        }),
        ('Settings', {
            'fields': ('is_active', 'featured', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    actions = ['mark_as_featured', 'mark_as_not_featured', 'activate_offers', 'deactivate_offers']
    
    def mark_as_featured(self, request, queryset):
        queryset.update(featured=True)
    mark_as_featured.short_description = "Mark selected offers as featured"
    
    def mark_as_not_featured(self, request, queryset):
        queryset.update(featured=False)
    mark_as_not_featured.short_description = "Remove featured status from selected offers"
    
    def activate_offers(self, request, queryset):
        queryset.update(is_active=True)
    activate_offers.short_description = "Activate selected offers"
    
    def deactivate_offers(self, request, queryset):
        queryset.update(is_active=False)
    deactivate_offers.short_description = "Deactivate selected offers"


# Customize admin site header
admin.site.site_header = "Tourism Management System"
admin.site.site_title = "Tourism Admin"
admin.site.index_title = "Welcome to Tourism Administration"


# About Page Admin
@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    """Admin for About Page content"""
    
    def has_add_permission(self, request):
        # Allow adding only if no AboutPage exists
        return not AboutPage.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion
        return False
    
    fieldsets = (
        ('Hero Section', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_description', 'hero_image'),
            'description': 'Content for the top hero section of the About page'
        }),
        ('Main Content', {
            'fields': ('main_title', 'main_content'),
            'description': 'Primary about content'
        }),
        ('Company Information', {
            'fields': ('company_name', 'established_year', 'mission_statement', 'vision_statement'),
            'description': 'Company details and statements'
        }),
        ('Images', {
            'fields': ('about_image1', 'about_image2', 'about_image3'),
            'description': 'Additional images for the about page'
        }),
        ('Statistics', {
            'fields': ('years_experience', 'happy_customers', 'destinations_covered', 'team_members'),
            'description': 'Numbers and statistics to showcase'
        }),
        ('Values & Features', {
            'fields': (
                ('value1_title', 'value1_icon'), 'value1_description',
                ('value2_title', 'value2_icon'), 'value2_description', 
                ('value3_title', 'value3_icon'), 'value3_description'
            ),
            'description': 'Company values or key features'
        }),
        ('Call to Action', {
            'fields': ('cta_title', 'cta_description', 'cta_button_text', 'cta_button_link'),
            'description': 'Bottom section call-to-action'
        }),
        ('Settings', {
            'fields': ('is_active',),
            'classes': ('collapse',)
        })
    )
    
    list_display = ('hero_title', 'company_name', 'is_active', 'updated_at')
    list_filter = ('is_active', 'updated_at')
    search_fields = ('hero_title', 'company_name', 'main_content')
    readonly_fields = ('created_at', 'updated_at')
    
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = list(super().get_readonly_fields(request, obj))
        if obj:  # Editing existing object
            readonly_fields.extend(['created_at', 'updated_at'])
        return readonly_fields




# Flight Models Admin Registration - CORRECTED VERSION
@admin.register(Airline)
class AirlineAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'code')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code')
        }),
        ('Media', {
            'fields': ('logo',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(FlightBanner)
class FlightBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'subtitle')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Banner Content', {
            'fields': ('title', 'subtitle', 'background_image')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        # Only allow one flight banner
        return not FlightBanner.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(FlightDestination)
class FlightDestinationAdmin(admin.ModelAdmin):
    list_display = ('city', 'country', 'airport_code', 'starting_price', 'is_featured', 'is_active')
    list_filter = ('country', 'is_featured', 'is_active', 'created_at')
    search_fields = ('city', 'country', 'airport_code', 'description')
    list_editable = ('is_featured', 'is_active', 'starting_price')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Destination Information', {
            'fields': ('city', 'country', 'airport_code')
        }),
        ('Content', {
            'fields': ('description', 'image')
        }),
        ('Flight Information', {
            'fields': ('starting_price', 'flights_per_day')
        }),
        ('Settings', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(FlightOffer)
class FlightOfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'discounted_price', 'original_price', 'discount_percentage', 'airline', 'status', 'valid_until')
    list_filter = ('status', 'airline', 'valid_until', 'is_featured', 'created_at')
    search_fields = ('title',)
    list_editable = ('status', 'discounted_price')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Offer Information', {
            'fields': ('title', 'airline')
        }),
        ('Route Details', {
            'fields': ('from_destination', 'to_destination')
        }),
        ('Flight Information', {
            'fields': ('duration', 'stops')
        }),
        ('Pricing', {
            'fields': ('original_price', 'discounted_price', 'discount_percentage')
        }),
        ('Validity', {
            'fields': ('valid_until',)
        }),
        ('Settings', {
            'fields': ('status', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    actions = ['mark_as_active', 'mark_as_expired']
    
    def mark_as_active(self, request, queryset):
        queryset.update(status='active')
    mark_as_active.short_description = "Mark selected offers as active"
    
    def mark_as_expired(self, request, queryset):
        queryset.update(status='expired')
    mark_as_expired.short_description = "Mark selected offers as expired"


@admin.register(FlightService)
class FlightServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'color', 'order', 'is_active', 'created_at')
    list_filter = ('color', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('is_active', 'order')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'title')
    
    fieldsets = (
        ('Service Information', {
            'fields': ('title', 'description')
        }),
        ('Display Settings', {
            'fields': ('icon', 'color', 'order')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(FlightStats)
class FlightStatsAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('label', 'value')
    list_editable = ('value', 'order', 'is_active')
    ordering = ('order', 'label')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Statistic Information', {
            'fields': ('label', 'value')
        }),
        ('Display', {
            'fields': ('order',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


# ======================== CAR HIRE ADMIN ========================

@admin.register(CarHireBanner)
class CarHireBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    list_editable = ('is_active',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description')
        }),
        ('Design', {
            'fields': ('background_image',)
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_link')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CarHireCompany)
class CarHireCompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'code', 'description')
    list_editable = ('is_active',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'description')
        }),
        ('Branding', {
            'fields': ('logo',)
        }),
        ('Contact', {
            'fields': ('website_url',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CarHireLocation)
class CarHireLocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'country', 'location_type', 'starting_price', 'is_featured', 'is_active')
    list_filter = ('location_type', 'is_featured', 'is_active', 'country', 'created_at')
    search_fields = ('city', 'country', 'airport_code', 'description')
    list_editable = ('is_featured', 'is_active', 'starting_price')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Location Details', {
            'fields': ('city', 'country', 'airport_code', 'location_type', 'address')
        }),
        ('Description & Media', {
            'fields': ('description', 'image')
        }),
        ('Geographic Coordinates', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)
        }),
        ('Pricing & Status', {
            'fields': ('starting_price', 'is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CarHireOffer)
class CarHireOfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'car_category', 'discounted_price', 'price_unit', 'status', 'is_featured')
    list_filter = ('status', 'car_category', 'transmission', 'fuel_type', 'is_featured', 'company', 'location')
    search_fields = ('title', 'description', 'car_model_example')
    list_editable = ('status', 'is_featured')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'valid_until'
    
    fieldsets = (
        ('Offer Details', {
            'fields': ('title', 'description', 'company', 'location')
        }),
        ('Car Information', {
            'fields': ('car_category', 'car_model_example', 'image')
        }),
        ('Car Features', {
            'fields': ('transmission', 'fuel_type', 'passenger_capacity', 'luggage_capacity')
        }),
        ('Pricing', {
            'fields': ('original_price', 'discounted_price', 'discount_percentage', 'price_unit')
        }),
        ('Availability & Status', {
            'fields': ('valid_until', 'status', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CarHireService)
class CarHireServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'color', 'order', 'is_active')
    list_filter = ('color', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('order', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'title')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'description')
        }),
        ('Display', {
            'fields': ('icon', 'color', 'order')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CarHireStats)
class CarHireStatsAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'description', 'order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('label', 'value', 'description')
    list_editable = ('value', 'order', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'label')
    
    fieldsets = (
        ('Statistic Details', {
            'fields': ('label', 'value', 'description')
        }),
        ('Display', {
            'fields': ('icon_class', 'order')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

# New Car Hire Admin Classes

class CarCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'car_size', 'transmission', 'fuel_type', 'base_price_per_day', 'featured', 'is_active']
    list_filter = ['car_size', 'transmission', 'fuel_type', 'featured', 'is_active']
    search_fields = ['name', 'typical_models', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['featured', 'is_active', 'base_price_per_day']
    ordering = ['order', 'name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'car_size', 'description', 'short_description')
        }),
        ('Vehicle Specifications', {
            'fields': ('typical_models', 'passenger_capacity', 'luggage_capacity', 'doors')
        }),
        ('Engine & Transmission', {
            'fields': ('transmission', 'fuel_type')
        }),
        ('Pricing & Features', {
            'fields': ('base_price_per_day', 'features')
        }),
        ('Visual', {
            'fields': ('icon_class', 'main_image')
        }),
        ('Settings', {
            'fields': ('is_active', 'featured', 'order')
        })
    )

admin.register(CarCategory)(CarCategoryAdmin)


class CarFeatureAdmin(admin.ModelAdmin):
    list_display = ['name', 'feature_type', 'price_per_day', 'price_per_rental', 'is_active']
    list_filter = ['feature_type', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['is_active', 'price_per_day', 'price_per_rental']
    ordering = ['feature_type', 'order', 'name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'feature_type', 'description', 'icon_class')
        }),
        ('Pricing', {
            'fields': ('price_per_day', 'price_per_rental')
        }),
        ('Settings', {
            'fields': ('is_active', 'order')
        })
    )

admin.register(CarFeature)(CarFeatureAdmin)


class CarRentalLocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'country', 'location_type', 'airport_code', 'featured', 'is_active']
    list_filter = ['location_type', 'country', 'city', 'featured', 'is_active']
    search_fields = ['name', 'city', 'country', 'address', 'airport_code']
    prepopulated_fields = {'slug': ('city', 'name')}
    list_editable = ['featured', 'is_active']
    ordering = ['country', 'city', 'order']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'location_type')
        }),
        ('Location Details', {
            'fields': ('city', 'country', 'address', 'latitude', 'longitude', 'airport_code')
        }),
        ('Operating Details', {
            'fields': ('opening_hours', 'contact_phone', 'contact_email')
        }),
        ('Additional Services', {
            'fields': ('shuttle_service', 'out_of_hours_return')
        }),
        ('Settings', {
            'fields': ('is_active', 'featured', 'order')
        })
    )

admin.register(CarRentalLocation)(CarRentalLocationAdmin)


class CarRentalCompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'rating', 'review_count', 'minimum_age', 'featured', 'is_active']
    list_filter = ['featured', 'is_active', 'minimum_age']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['featured', 'is_active', 'rating']
    filter_horizontal = ['locations']
    ordering = ['-featured', '-rating', 'name']
    
    fieldsets = (
        ('Company Details', {
            'fields': ('name', 'slug', 'description', 'logo', 'website_url', 'customer_service_phone')
        }),
        ('Ratings & Reviews', {
            'fields': ('rating', 'review_count')
        }),
        ('Policies', {
            'fields': ('minimum_age', 'young_driver_fee', 'cancellation_policy')
        }),
        ('Locations', {
            'fields': ('locations',)
        }),
        ('Settings', {
            'fields': ('is_active', 'featured')
        })
    )

admin.register(CarRentalCompany)(CarRentalCompanyAdmin)


class CarHireImageInline(admin.TabularInline):
    model = CarHireImage
    extra = 1
    fields = ['image', 'caption', 'image_type', 'order', 'is_featured']


class CarHireAdmin(admin.ModelAdmin):
    list_display = ['make_model', 'car_category', 'rental_company', 'pickup_location', 'base_price_per_day', 'rating', 'featured', 'is_active']
    list_filter = ['car_category', 'rental_company', 'pickup_location__city', 'fuel_policy', 'mileage_policy', 'featured', 'is_active']
    search_fields = ['make_model', 'license_plate', 'car_category__name', 'rental_company__name']
    list_editable = ['featured', 'is_active', 'base_price_per_day', 'rating']
    filter_horizontal = ['features']
    inlines = [CarHireImageInline]
    ordering = ['-featured', 'base_price_per_day']
    
    fieldsets = (
        ('Vehicle Information', {
            'fields': ('car_category', 'rental_company', 'make_model', 'year', 'license_plate')
        }),
        ('Availability & Location', {
            'fields': ('pickup_location', 'dropoff_location', 'available_from', 'available_until')
        }),
        ('Pricing', {
            'fields': ('base_price_per_day', 'weekend_surcharge')
        }),
        ('Policies & Terms', {
            'fields': ('fuel_policy', 'mileage_policy', 'mileage_limit', 'per_km_rate')
        }),
        ('Insurance & Requirements', {
            'fields': ('basic_insurance_included', 'theft_protection', 'collision_damage_waiver', 'minimum_age', 'credit_card_required')
        }),
        ('Features & Amenities', {
            'fields': ('features',)
        }),
        ('Images', {
            'fields': ('main_image',)
        }),
        ('Rating & Reviews', {
            'fields': ('rating', 'review_count')
        }),
        ('Settings', {
            'fields': ('is_active', 'featured', 'instant_confirmation', 'free_cancellation', 'cancellation_deadline_hours')
        })
    )

admin.register(CarHire)(CarHireAdmin)


class CarHireBookingExtraInline(admin.TabularInline):
    model = CarHireBookingExtra
    extra = 0
    fields = ['feature', 'quantity', 'price_per_unit', 'total_price']
    readonly_fields = ['total_price']


class CarHireBookingAdmin(admin.ModelAdmin):
    list_display = ['booking_reference', 'primary_driver_name', 'car_hire', 'pickup_datetime', 'total_price', 'status']
    list_filter = ['status', 'car_hire__rental_company', 'pickup_datetime', 'created_at']
    search_fields = ['booking_reference', 'primary_driver_name', 'primary_driver_email', 'car_hire__make_model']
    readonly_fields = ['booking_reference', 'created_at', 'updated_at']
    inlines = [CarHireBookingExtraInline]
    date_hierarchy = 'pickup_datetime'
    ordering = ['-created_at']
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking_reference', 'car_hire', 'status')
        }),
        ('Dates & Times', {
            'fields': ('pickup_datetime', 'dropoff_datetime', 'rental_days')
        }),
        ('Driver Information', {
            'fields': ('primary_driver_name', 'primary_driver_email', 'primary_driver_phone', 'primary_driver_age')
        }),
        ('License Information', {
            'fields': ('driver_license_number', 'driver_license_country', 'driver_license_expiry')
        }),
        ('Additional Information', {
            'fields': ('additional_drivers', 'flight_number', 'flight_arrival_time', 'special_requests')
        }),
        ('Pricing', {
            'fields': ('base_rental_price', 'extras_price', 'insurance_price', 'taxes_fees', 'total_price')
        }),
        ('Payment', {
            'fields': ('payment_method', 'payment_reference')
        }),
        ('Notes', {
            'fields': ('internal_notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'confirmed_at', 'cancelled_at'),
            'classes': ('collapse',)
        })
    )

admin.register(CarHireBooking)(CarHireBookingAdmin)


class CarHireReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer_name', 'car_hire', 'rating', 'rental_date', 'is_approved', 'created_at']
    list_filter = ['rating', 'is_approved', 'would_recommend', 'verified_booking', 'created_at']
    search_fields = ['reviewer_name', 'reviewer_email', 'title', 'review_text', 'car_hire__make_model']
    list_editable = ['is_approved']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Review Information', {
            'fields': ('car_hire', 'reviewer_name', 'reviewer_email')
        }),
        ('Review Content', {
            'fields': ('rating', 'title', 'review_text')
        }),
        ('Detailed Ratings', {
            'fields': ('cleanliness_rating', 'comfort_rating', 'value_rating', 'service_rating')
        }),
        ('Review Metadata', {
            'fields': ('rental_date', 'would_recommend', 'verified_booking')
        }),
        ('Status', {
            'fields': ('is_approved',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

admin.register(CarHireReview)(CarHireReviewAdmin)


class CarHireHeroSlideAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'subtitle', 'description']
    list_editable = ['order', 'is_active']
    ordering = ['order']
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description', 'background_image')
        }),
        ('Buttons', {
            'fields': ('primary_button_text', 'primary_button_link', 'secondary_button_text', 'secondary_button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        })
    )

admin.register(CarHireHeroSlide)(CarHireHeroSlideAdmin)


class CarHireAboutSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'updated_at']
    list_filter = ['is_active']
    search_fields = ['title', 'subtitle', 'description']
    
    fieldsets = (
        ('Content', {
            'fields': ('subtitle', 'title', 'description', 'image1', 'image2')
        }),
        ('Features', {
            'fields': (
                ('feature1_icon', 'feature1_title'), 'feature1_description',
                ('feature2_icon', 'feature2_title'), 'feature2_description',
                ('feature3_icon', 'feature3_title'), 'feature3_description'
            )
        }),
        ('Button', {
            'fields': ('button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        })
    )

admin.register(CarHireAboutSection)(CarHireAboutSectionAdmin)

# Enhanced BnB Air Admin Configuration

@admin.register(BnBProperty)
class BnBPropertyAdmin(admin.ModelAdmin):
    list_display = [
        'accommodation', 'title', 'availability_status', 
        'free_cancellation', 'instant_booking', 'total_bookings', 'created_at'
    ]
    list_filter = [
        'availability_status', 'free_cancellation', 'instant_booking', 'created_at'
    ]
    search_fields = ['accommodation__name', 'title', 'full_description']
    list_per_page = 25
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('accommodation', 'title', 'full_description')
        }),
        ('Enhanced Location', {
            'fields': ('zip_code',)
        }),
        ('Enhanced Pricing', {
            'fields': ('original_price',)
        }),
        ('Enhanced Features', {
            'fields': ('free_cancellation', 'instant_booking')
        }),
        ('Status', {
            'fields': ('availability_status',)
        }),
        ('Analytics', {
            'fields': ('total_bookings', 'last_booked')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['enable_free_cancellation', 'enable_instant_booking', 'set_available']
    
    def enable_free_cancellation(self, request, queryset):
        queryset.update(free_cancellation=True)
        self.message_user(request, f"{queryset.count()} properties enabled for free cancellation.")
    enable_free_cancellation.short_description = "Enable free cancellation"
    
    def enable_instant_booking(self, request, queryset):
        queryset.update(instant_booking=True)
        self.message_user(request, f"{queryset.count()} properties enabled for instant booking.")
    enable_instant_booking.short_description = "Enable instant booking"
    
    def set_available(self, request, queryset):
        queryset.update(availability_status='available')
        self.message_user(request, f"{queryset.count()} properties set as available.")
    set_available.short_description = "Set as available"

@admin.register(BnBBooking)
class BnBBookingAdmin(admin.ModelAdmin):
    list_display = [
        'booking_id', 'accommodation', 'guest_name', 'check_in_date', 
        'check_out_date', 'guests', 'total_amount', 'status', 'created_at'
    ]
    list_filter = ['status', 'created_at', 'check_in_date']
    search_fields = ['booking_id', 'guest_name', 'guest_email', 'accommodation__name']
    readonly_fields = ['booking_id', 'nights', 'subtotal', 'total_amount', 'guests']
    list_per_page = 25
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking_id', 'accommodation', 'status')
        }),
        ('Dates & Guests', {
            'fields': ('check_in_date', 'check_out_date', 'nights', 'adults', 'children', 'guests')
        }),
        ('Pricing', {
            'fields': ('subtotal', 'taxes', 'total_amount')
        }),
        ('Guest Information', {
            'fields': ('guest_name', 'guest_email', 'guest_phone')
        }),
        ('Additional Details', {
            'fields': ('special_requests',)
        }),
    )
    
    actions = ['confirm_bookings', 'cancel_bookings']
    
    def confirm_bookings(self, request, queryset):
        queryset.update(status='confirmed')
        self.message_user(request, f"{queryset.count()} bookings confirmed.")
    confirm_bookings.short_description = "Confirm selected bookings"
    
    def cancel_bookings(self, request, queryset):
        queryset.update(status='cancelled')
        self.message_user(request, f"{queryset.count()} bookings cancelled.")
    cancel_bookings.short_description = "Cancel selected bookings"

@admin.register(BnBReview)
class BnBReviewAdmin(admin.ModelAdmin):
    list_display = [
        'accommodation', 'guest_name', 'rating', 'title', 'is_approved', 'created_at'
    ]
    list_filter = ['rating', 'is_approved', 'created_at']
    search_fields = ['accommodation__name', 'guest_name', 'title', 'comment']
    list_per_page = 25
    
    fieldsets = (
        ('Review Information', {
            'fields': ('accommodation', 'guest_name', 'guest_email', 'is_approved')
        }),
        ('Rating', {
            'fields': ('rating', 'cleanliness_rating', 'location_rating', 'value_rating', 'communication_rating')
        }),
        ('Review Content', {
            'fields': ('title', 'comment')
        }),
    )
    
    actions = ['approve_reviews', 'disapprove_reviews']
    
    def approve_reviews(self, request, queryset):
        queryset.update(is_approved=True)
        self.message_user(request, f"{queryset.count()} reviews approved.")
    approve_reviews.short_description = "Approve selected reviews"
    
    def disapprove_reviews(self, request, queryset):
        queryset.update(is_approved=False)
        self.message_user(request, f"{queryset.count()} reviews disapproved.")
    disapprove_reviews.short_description = "Disapprove selected reviews"

@admin.register(BnBAvailabilityCalendar)
class BnBAvailabilityCalendarAdmin(admin.ModelAdmin):
    list_display = ['accommodation', 'date', 'is_available', 'price_override', 'notes']
    list_filter = ['is_available', 'date']
    search_fields = ['accommodation__name', 'notes']
    list_per_page = 25
    date_hierarchy = 'date'

@admin.register(BnBAnalytics)
class BnBAnalyticsAdmin(admin.ModelAdmin):
    list_display = [
        'accommodation', 'total_views', 'total_bookings', 'total_revenue', 
        'occupancy_rate', 'last_updated'
    ]
    list_filter = ['last_updated']
    search_fields = ['accommodation__name']
    readonly_fields = [
        'total_views', 'unique_views', 'views_this_month', 'total_bookings',
        'successful_bookings', 'cancelled_bookings', 'total_revenue',
        'revenue_this_month', 'revenue_this_year', 'occupancy_rate',
        'average_daily_rate', 'last_updated'
    ]
    list_per_page = 25
    
    fieldsets = (
        ('View Statistics', {
            'fields': ('total_views', 'unique_views', 'views_this_month')
        }),
        ('Booking Statistics', {
            'fields': ('total_bookings', 'successful_bookings', 'cancelled_bookings')
        }),
        ('Revenue', {
            'fields': ('total_revenue', 'revenue_this_month', 'revenue_this_year')
        }),
        ('Performance Metrics', {
            'fields': ('occupancy_rate', 'average_daily_rate')
        }),
        ('Metadata', {
            'fields': ('last_updated',)
        }),
    )


# ======================== HOTEL ADMIN ========================

@admin.register(HotelBanner)
class HotelBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    list_editable = ('is_active',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description')
        }),
        ('Media', {
            'fields': ('background_image',)
        }),
        ('Button Settings', {
            'fields': ('button_text', 'button_link'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        # Only allow one hotel banner
        return not HotelBanner.objects.exists()


@admin.register(HotelService)
class HotelServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_class', 'color_class', 'featured', 'is_active', 'order')
    list_filter = ('color_class', 'featured', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'short_description')
    list_editable = ('featured', 'is_active', 'order')
    ordering = ('order', 'title')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'short_description', 'description')
        }),
        ('Visual Settings', {
            'fields': ('icon_class', 'color_class')
        }),
        ('Display Settings', {
            'fields': ('featured', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    actions = ['mark_as_featured', 'mark_as_not_featured']
    
    def mark_as_featured(self, request, queryset):
        queryset.update(featured=True)
        self.message_user(request, f"{queryset.count()} services marked as featured.")
    mark_as_featured.short_description = "Mark selected services as featured"
    
    def mark_as_not_featured(self, request, queryset):
        queryset.update(featured=False)
        self.message_user(request, f"{queryset.count()} services unmarked from featured.")
    mark_as_not_featured.short_description = "Remove selected services from featured"


@admin.register(HotelStats)
class HotelStatsAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'description', 'icon_class', 'is_active', 'order')
    list_filter = ('is_active', 'created_at')
    search_fields = ('label', 'value', 'description')
    list_editable = ('is_active', 'order')
    ordering = ('order', 'label')
    
    fieldsets = (
        ('Statistics Data', {
            'fields': ('label', 'value', 'description')
        }),
        ('Display Settings', {
            'fields': ('icon_class', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
