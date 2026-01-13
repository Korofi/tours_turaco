"""
Add this TourOffer model to your tourism/models.py file
"""

# Add this import at the top of tourism/models.py if not already present
from django.utils import timezone

# Add this model to your tourism/models.py file after the existing models
class TourOffer(models.Model):
    """Special offers and deals for tour packages"""
    title = models.CharField(max_length=200, help_text="Offer title (e.g., 'Himalay, Nepal')")
    subtitle = models.CharField(max_length=200, default="Last Discount for you", help_text="Section subtitle")
    main_title = models.CharField(max_length=200, default="Offer Deals & Discount", help_text="Section main title")
    
    # Offer Details
    price = models.CharField(max_length=100, help_text="Display price (e.g., '$499.00 USD')")
    original_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, help_text="Original price before discount")
    discount_percentage = models.PositiveIntegerField(default=0, help_text="Discount percentage (0-100)")
    
    # Images
    image = models.ImageField(upload_to='tour/offers/', help_text="Offer image")
    
    # Countdown Timer
    offer_expires_at = models.DateTimeField(help_text="When this offer expires")
    
    # Description
    description = models.TextField(blank=True, help_text="Offer description")
    
    # Button
    button_text = models.CharField(max_length=50, default="Get More Offer", help_text="Action button text")
    button_link = models.CharField(max_length=200, default="/contact", help_text="Button link")
    
    # Related Tour (optional)
    related_tour = models.ForeignKey('Tour', on_delete=models.CASCADE, blank=True, null=True, help_text="Link to specific tour")
    related_destination = models.ForeignKey('TourDestination', on_delete=models.CASCADE, blank=True, null=True, help_text="Link to specific destination")
    
    # Settings
    is_active = models.BooleanField(default=True, help_text="Show this offer")
    featured = models.BooleanField(default=False, help_text="Show in main offer section")
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-featured', '-created_at']
        verbose_name = "Tour Offer"
        verbose_name_plural = "Tour Offers"
    
    def __str__(self):
        return f"{self.title} - {self.price}"
    
    def is_expired(self):
        """Check if offer has expired"""
        return timezone.now() > self.offer_expires_at
    
    def time_remaining(self):
        """Get time remaining until expiry"""
        if self.is_expired():
            return None
        return self.offer_expires_at - timezone.now()


# Also add this to your tourism/admin.py
class TourOfferAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'is_active', 'featured', 'offer_expires_at', 'created_at']
    list_filter = ['is_active', 'featured', 'created_at']
    search_fields = ['title', 'description']
    prepopulated_fields = {}
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'subtitle', 'main_title', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'original_price', 'discount_percentage')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Timer', {
            'fields': ('offer_expires_at',)
        }),
        ('Action Button', {
            'fields': ('button_text', 'button_link')
        }),
        ('Relations', {
            'fields': ('related_tour', 'related_destination')
        }),
        ('Settings', {
            'fields': ('is_active', 'featured', 'order')
        })
    )

# Register in admin
admin.site.register(TourOffer, TourOfferAdmin)
