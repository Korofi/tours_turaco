from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify
from django.utils import timezone


class Category(models.Model):
    """Base category model for organizing content"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Destination(models.Model):
    """Tourist destinations"""
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('hard', 'Hard'),
        ('extreme', 'Extreme'),
    ]
    
    # Basic Information
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='destinations')
    description = models.TextField(help_text="Full detailed description for detail page")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Location Details
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    # Images
    main_image = models.ImageField(upload_to='destinations/', help_text="Main card image")
    hero_image = models.ImageField(upload_to='destinations/hero/', blank=True, null=True, help_text="Large hero image for detail page")
    
    # Pricing and Details
    price = models.DecimalField(max_digits=10, decimal_places=2)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='easy')
    duration_days = models.PositiveIntegerField(default=1)
    max_group_size = models.PositiveIntegerField(default=10)
    min_age = models.PositiveIntegerField(default=0)
    
    # Detail Page Content
    overview = models.TextField(blank=True, help_text="Overview section for detail page")
    highlights = models.TextField(blank=True, help_text="Key highlights, one per line")
    what_to_expect = models.TextField(blank=True, help_text="What visitors can expect")
    what_to_bring = models.TextField(blank=True, help_text="What visitors should bring")
    important_notes = models.TextField(blank=True, help_text="Important information and notes")
    best_time_to_visit = models.TextField(blank=True, help_text="Best time to visit this destination")
    local_cuisine = models.TextField(blank=True, help_text="Information about local food")
    local_culture = models.TextField(blank=True, help_text="Cultural information")
    transportation = models.TextField(blank=True, help_text="How to get there")
    accommodation_info = models.TextField(blank=True, help_text="Where to stay")
    
    # Settings
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('destination-detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.name


class DestinationImage(models.Model):
    """Additional images for destinations"""
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='destinations/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.destination.name} - Image {self.id}"



class TourType(models.Model):
    """Tour type categories - manageable through admin"""
    name = models.CharField(max_length=100, unique=True, help_text="Tour type name (e.g., Adventure, Cultural)")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, help_text="Description of this tour type")
    icon = models.CharField(max_length=50, blank=True, help_text="CSS icon class or emoji")
    color = models.CharField(max_length=7, default='#007bff', help_text="Hex color code for this type")
    order = models.PositiveIntegerField(default=0, help_text="Display order (lower numbers first)")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tour Type"
        verbose_name_plural = "Tour Types"

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Tour(models.Model):
    """Tour packages"""
        # Basic Information
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    destinations = models.ManyToManyField(Destination, related_name='tours')
    tour_type = models.ForeignKey(TourType, on_delete=models.PROTECT, related_name="tours", help_text="Tour type category")
    description = models.TextField(help_text="Full detailed description for detail page")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Images
    main_image = models.ImageField(upload_to='tours/', help_text="Main card image")
    hero_image = models.ImageField(upload_to='tours/hero/', blank=True, null=True, help_text="Large hero image for detail page")
    
    # Pricing and Duration
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_days = models.PositiveIntegerField()
    duration_nights = models.PositiveIntegerField()
    
    # Group Details
    max_group_size = models.PositiveIntegerField(default=15)
    min_group_size = models.PositiveIntegerField(default=1)
    difficulty_level = models.CharField(max_length=20, choices=Destination.DIFFICULTY_CHOICES, default='easy')
    
    # Tour Details
    includes = models.TextField(help_text="What's included in the tour, one item per line")
    excludes = models.TextField(help_text="What's not included, one item per line", blank=True)
    itinerary = models.TextField(help_text="Detailed day-by-day itinerary")
    departure_location = models.CharField(max_length=200)
    return_location = models.CharField(max_length=200)
    departure_time = models.TimeField(blank=True, null=True, help_text="Daily departure time")
    return_time = models.TimeField(blank=True, null=True, help_text="Daily return time")
    
    # Additional Detail Page Content
    overview = models.TextField(blank=True, help_text="Tour overview for detail page")
    highlights = models.TextField(blank=True, help_text="Tour highlights, one per line")
    what_to_expect = models.TextField(blank=True, help_text="What participants can expect")
    what_to_bring = models.TextField(blank=True, help_text="What participants should bring")
    physical_requirements = models.TextField(blank=True, help_text="Physical fitness requirements")
    age_restrictions = models.TextField(blank=True, help_text="Age restrictions and recommendations")
    safety_information = models.TextField(blank=True, help_text="Safety guidelines and information")
    cancellation_policy = models.TextField(blank=True, help_text="Cancellation and refund policy")
    meeting_point = models.TextField(blank=True, help_text="Where to meet for the tour")
    
    # Settings
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Activity(models.Model):
    """Activities available at destinations"""
    ACTIVITY_TYPE_CHOICES = [
        ('outdoor', 'Outdoor'),
        ('indoor', 'Indoor'),
        ('water', 'Water Sports'),
        ('adventure', 'Adventure'),
        ('cultural', 'Cultural'),
        ('relaxation', 'Relaxation'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPE_CHOICES)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    destinations = models.ManyToManyField(Destination, related_name='activities')
    main_image = models.ImageField(upload_to='activities/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_hours = models.DecimalField(max_digits=4, decimal_places=2)
    min_participants = models.PositiveIntegerField(default=1)
    max_participants = models.PositiveIntegerField(default=20)
    min_age = models.PositiveIntegerField(default=0)
    difficulty_level = models.CharField(max_length=20, choices=Destination.DIFFICULTY_CHOICES, default='easy')
    equipment_provided = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Activities"
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Resort(models.Model):
    """Resort accommodations"""
    STAR_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='resorts')
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    address = models.TextField()
    star_rating = models.IntegerField(choices=STAR_CHOICES)
    main_image = models.ImageField(upload_to='resorts/')
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    total_rooms = models.PositiveIntegerField()
    amenities = models.TextField(help_text="List of amenities")
    policies = models.TextField(help_text="Hotel policies", blank=True)
    check_in_time = models.TimeField()
    check_out_time = models.TimeField()
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-star_rating', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.star_rating} Stars)"


class TourGuide(models.Model):
    """Tour guides"""
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('es', 'Spanish'),
        ('fr', 'French'),
        ('de', 'German'),
        ('it', 'Italian'),
        ('ar', 'Arabic'),
        ('zh', 'Chinese'),
        ('ja', 'Japanese'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    bio = models.TextField()
    experience_years = models.PositiveIntegerField()
    specializations = models.ManyToManyField(Category, related_name='tour_guides')
    destinations = models.ManyToManyField(Destination, related_name='tour_guides')
    languages = models.CharField(max_length=200, help_text="Comma-separated language codes")
    profile_image = models.ImageField(upload_to='tour_guides/')
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField()
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    certifications = models.TextField(blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rating', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}")
        super().save(*args, **kwargs)

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.get_full_name()


class Service(models.Model):
    """Tourism services"""
    SERVICE_TYPE_CHOICES = [
        ('airbnb', 'Air BnB'),
        ('car_hire', 'Car Hire'),
        ('packages', 'Packages'),
        ('ticketing', 'Ticketing'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    main_image = models.ImageField(upload_to='services/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100, help_text="e.g., '2 hours', '1 day', 'per trip'")
    available_destinations = models.ManyToManyField(Destination, related_name='services', blank=True)
    features = models.TextField(help_text="Key features of the service")
    terms_conditions = models.TextField(blank=True)
    contact_info = models.TextField(blank=True)
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ShopItem(models.Model):
    """Shop items for tourism merchandise"""
    ITEM_TYPE_CHOICES = [
        ('souvenir', 'Souvenir'),
        ('clothing', 'Clothing'),
        ('equipment', 'Equipment'),
        ('book', 'Book/Guide'),
        ('accessory', 'Accessory'),
        ('gift', 'Gift'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='shop_items')
    item_type = models.CharField(max_length=20, choices=ITEM_TYPE_CHOICES)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    main_image = models.ImageField(upload_to='shop/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    stock_quantity = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=50, unique=True)
    weight = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    dimensions = models.CharField(max_length=100, blank=True)
    material = models.CharField(max_length=100, blank=True)
    featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_discounted_price(self):
        return self.discount_price if self.discount_price else self.price

    def __str__(self):
        return self.name


class Blog(models.Model):
    """Blog posts about tourism"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='blog_posts')
    content = models.TextField()
    excerpt = models.CharField(max_length=300)
    featured_image = models.ImageField(upload_to='blog/')
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated tags")
    related_destinations = models.ManyToManyField(Destination, related_name='blog_posts', blank=True)
    related_tours = models.ManyToManyField(Tour, related_name='blog_posts', blank=True)
    featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-published_at', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Gallery(models.Model):
    """Gallery images for general tourism content"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='gallery_images')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='gallery_images', blank=True, null=True)
    photographer = models.CharField(max_length=100, blank=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Gallery"
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class Pricing(models.Model):
    """Pricing plans for different services"""
    PLAN_TYPE_CHOICES = [
        ('basic', 'Basic'),
        ('standard', 'Standard'),
        ('premium', 'Premium'),
        ('vip', 'VIP'),
    ]
    
    name = models.CharField(max_length=200)
    plan_type = models.CharField(max_length=20, choices=PLAN_TYPE_CHOICES)
    description = models.TextField()
    features = models.TextField(help_text="List of features included")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100, help_text="e.g., 'per person', 'per day', 'per tour'")
    popular = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['price']

    def __str__(self):
        return f"{self.name} - {self.plan_type}"


class FAQ(models.Model):
    """Frequently Asked Questions"""
    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='faqs', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        ordering = ['order', 'question']

    def __str__(self):
        return self.question[:100]


class Contact(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Review(models.Model):
    """Reviews for destinations, tours, activities, etc."""
    CONTENT_TYPE_CHOICES = [
        ('destination', 'Destination'),
        ('tour', 'Tour'),
        ('activity', 'Activity'),
        ('resort', 'Resort'),
        ('tour_guide', 'Tour Guide'),
        ('service', 'Service'),
        ('shop_item', 'Shop Item'),
    ]
    
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPE_CHOICES)
    object_id = models.PositiveIntegerField()
    reviewer_name = models.CharField(max_length=200)
    reviewer_email = models.EmailField()
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    title = models.CharField(max_length=200)
    comment = models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['content_type', 'object_id', 'reviewer_email']

    def __str__(self):
        return f"{self.reviewer_name} - {self.rating} stars"


class HeroSlide(models.Model):
    """Hero slider content for homepage"""
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    background_image = models.ImageField(upload_to='hero_slides/')
    primary_button_text = models.CharField(max_length=50, default="Explore Tours")
    primary_button_link = models.CharField(max_length=200, default="/tour")
    secondary_button_text = models.CharField(max_length=50, default="Our Services")
    secondary_button_link = models.CharField(max_length=200, default="/service")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Hero Slide"
        verbose_name_plural = "Hero Slides"

    def __str__(self):
        return self.title


class AboutSection(models.Model):
    """About section content for homepage"""
    subtitle = models.CharField(max_length=200, default="Let's Go Together")
    title = models.CharField(max_length=200, default="Plan Your Trip With us")
    description = models.TextField()
    image1 = models.ImageField(upload_to='about/', help_text="Main about image")
    image2 = models.ImageField(upload_to='about/', help_text="Secondary image", blank=True, null=True)
    image3 = models.ImageField(upload_to='about/', help_text="Third image", blank=True, null=True)
    feature1_icon = models.CharField(max_length=100, default="map3.svg", help_text="Icon filename or class")
    feature1_title = models.CharField(max_length=100, default="Exclusive Trip")
    feature1_description = models.TextField(default="There are many variations of passages of available but the majority.")
    feature2_icon = models.CharField(max_length=100, default="guide.svg", help_text="Icon filename or class")
    feature2_title = models.CharField(max_length=100, default="Professional Guide")
    feature2_description = models.TextField(default="There are many variations of passages of available but the majority.")
    button_text = models.CharField(max_length=50, default="Learn More")
    button_link = models.CharField(max_length=200, default="/about")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "About Section"
        verbose_name_plural = "About Section"

    def __str__(self):
        return "About Section Content"


class Counter(models.Model):
    """Counter/Statistics section for homepage"""
    title = models.CharField(max_length=100)
    count = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True, help_text="e.g., k, +, %")
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class or icon name")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Counter/Statistic"
        verbose_name_plural = "Counters/Statistics"

    def get_display_count(self):
        return f"{self.count}{self.suffix}"

    def __str__(self):
        return f"{self.title}: {self.get_display_count()}"


class Testimonial(models.Model):
    """Customer testimonials for homepage"""
    reviewer_name = models.CharField(max_length=200)
    reviewer_title = models.CharField(max_length=100, default="Traveller")
    reviewer_image = models.ImageField(upload_to='testimonials/')
    testimonial_text = models.TextField()
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], default=5)
    related_destination = models.ForeignKey(Destination, on_delete=models.SET_NULL, blank=True, null=True, related_name='testimonials')
    related_tour = models.ForeignKey(Tour, on_delete=models.SET_NULL, blank=True, null=True, related_name='testimonials')
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', 'order', '-created_at']

    def __str__(self):
        return f"{self.reviewer_name} - {self.rating} stars"


class BrandLogo(models.Model):
    """Partner/sponsor logos for homepage"""
    name = models.CharField(max_length=200)
    logo_image = models.ImageField(upload_to='brands/')
    website_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Brand Logo"
        verbose_name_plural = "Brand Logos"

    def __str__(self):
        return self.name


class NewsletterSubscription(models.Model):
    """Newsletter subscription management"""
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = "Newsletter Subscription"
        verbose_name_plural = "Newsletter Subscriptions"

    def __str__(self):
        return self.email


class SocialMediaLink(models.Model):
    """Social media links for footer and other sections"""
    PLATFORM_CHOICES = [
        ('facebook', 'Facebook'),
        ('twitter', 'Twitter'),
        ('instagram', 'Instagram'),
        ('linkedin', 'LinkedIn'),
        ('youtube', 'YouTube'),
        ('tiktok', 'TikTok'),
        ('whatsapp', 'WhatsApp'),
        ('telegram', 'Telegram'),
        ('pinterest', 'Pinterest'),
        ('snapchat', 'Snapchat'),
    ]
    
    name = models.CharField(max_length=100, help_text="Display name for the social media")
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    url = models.URLField(help_text="Full URL to your social media profile")
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class (e.g., fab fa-facebook-f)")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Social Media Link"
        verbose_name_plural = "Social Media Links"

    def save(self, *args, **kwargs):
        # Auto-set icon class based on platform if not provided
        if not self.icon_class:
            icon_mapping = {
                'facebook': 'fab fa-facebook-f',
                'twitter': 'fab fa-twitter',
                'instagram': 'fab fa-instagram',
                'linkedin': 'fab fa-linkedin-in',
                'youtube': 'fab fa-youtube',
                'tiktok': 'fab fa-tiktok',
                'whatsapp': 'fab fa-whatsapp',
                'telegram': 'fab fa-telegram',
                'pinterest': 'fab fa-pinterest-p',
                'snapchat': 'fab fa-snapchat-ghost',
            }
            self.icon_class = icon_mapping.get(self.platform, 'fas fa-link')
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_platform_display()})"


class SocialMediaPost(models.Model):
    """Social media posts for Instagram gallery and similar sections"""
    title = models.CharField(max_length=200, help_text="Post title or description")
    image = models.ImageField(upload_to='social_posts/', help_text="Post image")
    post_url = models.URLField(help_text="Link to the actual social media post")
    platform = models.CharField(max_length=20, choices=SocialMediaLink.PLATFORM_CHOICES, default='instagram')
    is_featured = models.BooleanField(default=False, help_text="Show in featured sections like footer")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    posted_date = models.DateTimeField(help_text="When the post was made on social media")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', 'order', '-posted_date']
        verbose_name = "Social Media Post"
        verbose_name_plural = "Social Media Posts"

    def __str__(self):
        return f"{self.title} - {self.get_platform_display()}"


class ServiceType(models.Model):
    """Service types for booking form"""
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Package, Hotel, Air Ticket, Car")
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class")
    description = models.TextField(blank=True, help_text="Optional description for the service type")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order in dropdown")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Service Type"
        verbose_name_plural = "Service Types"

    def __str__(self):
        return self.name


class AccommodationLocation(models.Model):
    """Hotel/accommodation locations for booking form"""
    name = models.CharField(max_length=200, help_text="Hotel or accommodation name")
    location = models.CharField(max_length=200, help_text="City or area location")
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='accommodation_locations', blank=True, null=True)
    star_rating = models.IntegerField(choices=Resort.STAR_CHOICES, blank=True, null=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='accommodations/', blank=True, null=True)
    price_range = models.CharField(max_length=50, blank=True, help_text="e.g., $100-200 per night")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order in dropdown")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Accommodation Location"
        verbose_name_plural = "Accommodation Locations"

    def __str__(self):
        if self.location:
            return f"{self.name} - {self.location}"
        return self.name


class CarType(models.Model):
    """Car types for car rental booking form"""
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Economy, Compact, SUV, Luxury")
    description = models.TextField(blank=True, help_text="Description of the car type")
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class")
    features = models.TextField(blank=True, help_text="Key features, one per line")
    typical_models = models.CharField(max_length=500, blank=True, help_text="Typical car models for this type")
    passenger_capacity = models.PositiveIntegerField(default=4, help_text="Number of passengers")
    luggage_capacity = models.PositiveIntegerField(default=2, help_text="Number of luggage pieces")
    fuel_type = models.CharField(max_length=50, blank=True, help_text="e.g., Petrol, Diesel, Electric, Hybrid")
    transmission = models.CharField(max_length=50, blank=True, help_text="e.g., Manual, Automatic")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order in dropdown")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Car Type"
        verbose_name_plural = "Car Types"

    def __str__(self):
        return self.name


class PackageType(models.Model):
    """Package types for tour packages booking form"""
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Honeymoon Package, Family Package, Adventure Package")
    description = models.TextField(blank=True, help_text="Description of the package type")
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class")
    target_audience = models.CharField(max_length=200, blank=True, help_text="e.g., Couples, Families, Solo Travelers")
    typical_duration = models.CharField(max_length=50, blank=True, help_text="e.g., 3-5 days, 1 week, 2 weeks")
    includes = models.TextField(blank=True, help_text="What's typically included, one item per line")
    highlights = models.TextField(blank=True, help_text="Package highlights, one per line")
    min_group_size = models.PositiveIntegerField(default=1, help_text="Minimum group size")
    max_group_size = models.PositiveIntegerField(default=10, help_text="Maximum group size")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order in dropdown")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Package Type"
        verbose_name_plural = "Package Types"

    def __str__(self):
        return self.name


# Airbnb Models
class AirbnbHeroSlide(models.Model):
    """Hero slides for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Welcome to Our")
    title = models.CharField(max_length=300, default="Elite Airbnb Services")
    background_image = models.ImageField(upload_to='airbnb/hero/', help_text="Hero background image")
    primary_button_text = models.CharField(max_length=50, default="Explore Stays")
    primary_button_link = models.CharField(max_length=200, default="/accommodation")
    secondary_button_text = models.CharField(max_length=50, default="Our Services")
    secondary_button_link = models.CharField(max_length=200, default="/service")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Airbnb Hero Slide"
        verbose_name_plural = "Airbnb Hero Slides"

    def __str__(self):
        return self.title


class AirbnbAboutSection(models.Model):
    """About section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Welcome to Airbnb")
    title = models.CharField(max_length=300, default="Our goal amazing accommodation experiences.")
    description = models.TextField(default="There are many variations of passages of available but the majority have suffered alteration in some form, by injected hum randomised words.")
    image1 = models.ImageField(upload_to='airbnb/about/', help_text="First about image")
    image2 = models.ImageField(upload_to='airbnb/about/', help_text="Second about image")
    video_url = models.URLField(blank=True, help_text="YouTube video URL for popup")
    feature1_icon = models.CharField(max_length=100, default="about_1_1.svg")
    feature1_title = models.CharField(max_length=100, default="Exclusive Properties")
    feature1_description = models.TextField(default="There are many variations of passages of available but the majority.")
    feature2_icon = models.CharField(max_length=100, default="about_1_2.svg")
    feature2_title = models.CharField(max_length=100, default="Safety First Always")
    feature2_description = models.TextField(default="There are many variations of passages of available but the majority.")
    feature3_icon = models.CharField(max_length=100, default="about_1_3.svg")
    feature3_title = models.CharField(max_length=100, default="Professional Hosts")
    feature3_description = models.TextField(default="There are many variations of passages of available but the majority.")
    button_text = models.CharField(max_length=50, default="Learn More")
    button_link = models.CharField(max_length=200, default="/about")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb About Section"
        verbose_name_plural = "Airbnb About Section"

    def __str__(self):
        return "Airbnb About Section Content"


class AirbnbPropertySection(models.Model):
    """For Sale & Rent section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="For Sale & Rent")
    title = models.CharField(max_length=300, default="Choose Your Perfect Property")
    description = models.TextField(blank=True, help_text="Optional description for the section")
    background_image = models.ImageField(upload_to='airbnb/property_section/', blank=True, null=True, help_text="Background image for the section")
    section_image = models.ImageField(upload_to='airbnb/property_section/', blank=True, null=True, help_text="Additional section image")
    button_text = models.CharField(max_length=50, default="View All Properties")
    button_link = models.CharField(max_length=200, default="/accommodation")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Property Section"
        verbose_name_plural = "Airbnb Property Section"

    def __str__(self):
        return "Airbnb Property Section Content"


class AirbnbExploreSection(models.Model):
    """Explore section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Explore Us")
    title = models.CharField(max_length=300, default="A truly exceptional accommodation experience")
    description = models.TextField(blank=True)
    
    # Gallery Images for the Explore section
    gallery_image_1 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="First gallery image")
    gallery_image_2 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Second gallery image")
    gallery_image_3 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Third gallery image")
    gallery_image_4 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Fourth gallery image")
    gallery_image_5 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Fifth gallery image")
    gallery_image_6 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Sixth gallery image")
    gallery_image_7 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Seventh gallery image")
    gallery_image_8 = models.ImageField(upload_to='airbnb/explore/', blank=True, null=True, help_text="Eighth gallery image")
    
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Explore Section"
        verbose_name_plural = "Airbnb Explore Section"

    def __str__(self):
        return "Airbnb Explore Section Content"


class AirbnbTeamSection(models.Model):
    """Team section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Our Team")
    title = models.CharField(max_length=300, default="Meet with Our Hosts")
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Team Section"
        verbose_name_plural = "Airbnb Team Section"

    def __str__(self):
        return "Airbnb Team Section Content"


class AirbnbTeamMember(models.Model):
    """Individual team members for Airbnb page"""
    name = models.CharField(max_length=200, help_text="Team member's full name")
    position = models.CharField(max_length=100, default="Tourist Guide", help_text="Job title or position")
    bio = models.TextField(blank=True, help_text="Short biography or description")
    image = models.ImageField(upload_to='airbnb/team/', help_text="Team member's photo")
    
    # Social media links
    facebook_url = models.URLField(blank=True, help_text="Facebook profile URL")
    twitter_url = models.URLField(blank=True, help_text="Twitter profile URL")
    linkedin_url = models.URLField(blank=True, help_text="LinkedIn profile URL")
    youtube_url = models.URLField(blank=True, help_text="YouTube channel URL")
    instagram_url = models.URLField(blank=True, help_text="Instagram profile URL")
    
    # Contact information
    email = models.EmailField(blank=True, help_text="Contact email")
    phone = models.CharField(max_length=20, blank=True, help_text="Contact phone number")
    
    # Additional details
    experience_years = models.PositiveIntegerField(default=0, help_text="Years of experience")
    specialties = models.CharField(max_length=300, blank=True, help_text="Specialties or areas of expertise")
    languages = models.CharField(max_length=200, blank=True, help_text="Languages spoken (comma-separated)")
    
    # Display settings
    featured = models.BooleanField(default=False, help_text="Show in featured team sections")
    order = models.PositiveIntegerField(default=0, help_text="Display order in team section")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', 'order', 'name']
        verbose_name = "Airbnb Team Member"
        verbose_name_plural = "Airbnb Team Members"

    def __str__(self):
        return f"{self.name} - {self.position}"
    
    def get_social_links(self):
        """Return a list of social media links that are not empty"""
        social_links = []
        social_platforms = [
            ('facebook', self.facebook_url, 'fab fa-facebook-f'),
            ('twitter', self.twitter_url, 'fab fa-twitter'),
            ('linkedin', self.linkedin_url, 'fab fa-linkedin-in'),
            ('youtube', self.youtube_url, 'fab fa-youtube'),
            ('instagram', self.instagram_url, 'fab fa-instagram'),
        ]
        
        for platform, url, icon_class in social_platforms:
            if url:
                social_links.append({
                    'platform': platform,
                    'url': url,
                    'icon_class': icon_class
                })
        
        return social_links


class AirbnbTestimonialSection(models.Model):
    """Testimonial section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Testimonial")
    title = models.CharField(max_length=300, default="What Client Say About us")
    description = models.TextField(blank=True, help_text="Optional description for the testimonial section")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Testimonial Section"
        verbose_name_plural = "Airbnb Testimonial Section"

    def __str__(self):
        return "Airbnb Testimonial Section Content"


class AirbnbContactSection(models.Model):
    """Contact section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="Get in touch")
    title = models.CharField(max_length=300, default="Warm greetings, everyone!")
    description = models.TextField(blank=True)
    contact_image = models.ImageField(upload_to='airbnb/contact/', blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Contact Section"
        verbose_name_plural = "Airbnb Contact Section"

    def __str__(self):
        return "Airbnb Contact Section Content"


class AirbnbTestimonial(models.Model):
    """Testimonials for Airbnb page"""
    reviewer_name = models.CharField(max_length=200)
    reviewer_title = models.CharField(max_length=100, default="Guest")
    reviewer_image = models.ImageField(upload_to='airbnb/testimonials/')
    testimonial_text = models.TextField()
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], default=5)
    property_stayed = models.CharField(max_length=200, blank=True, help_text="Property name where guest stayed")
    stay_date = models.DateField(blank=True, null=True, help_text="When the guest stayed")
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', 'order', '-created_at']
        verbose_name = "Airbnb Testimonial"
        verbose_name_plural = "Airbnb Testimonials"

    def __str__(self):
        return f"{self.reviewer_name} - {self.rating} stars"


class AirbnbBlogSection(models.Model):
    """Blog section for Airbnb page"""
    subtitle = models.CharField(max_length=200, default="News And Blog")
    title = models.CharField(max_length=300, default="Airbnb's Latest News and Insights")
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Airbnb Blog Section"
        verbose_name_plural = "Airbnb Blog Section"

    def __str__(self):
        return "Airbnb Blog Section Content"


class AirbnbBlogPost(models.Model):
    """Blog posts specific to Airbnb page"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    excerpt = models.TextField(max_length=500)
    content = models.TextField()
    featured_image = models.ImageField(upload_to='airbnb/blog/')
    author = models.CharField(max_length=200, default="Admin")
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated tags")
    category = models.CharField(max_length=100, default="Airbnb")
    featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    published_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-published_at']
        verbose_name = "Airbnb Blog Post"
        verbose_name_plural = "Airbnb Blog Posts"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class AirbnbAccommodation(models.Model):
    """Airbnb-specific accommodations/yachts for home-yacht page"""
    # Basic Information
    name = models.CharField(max_length=200, help_text="Yacht/property name")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(help_text="Full property description")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Property Details
    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.DecimalField(max_digits=3, decimal_places=1, default=1.0)
    max_guests = models.PositiveIntegerField(default=2)
    property_type = models.CharField(max_length=100, default="Yacht", help_text="e.g., Yacht, Catamaran, Villa")
    
    # Images
    main_image = models.ImageField(upload_to='airbnb/accommodations/', help_text="Main property image")
    
    # Pricing
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Host Information
    host_name = models.CharField(max_length=100)
    
    # Statistics
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=4.8)
    review_count = models.PositiveIntegerField(default=0)
    
    # Settings
    featured = models.BooleanField(default=True, help_text="Show in home-yacht page slider")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-rating', '-created_at']
        verbose_name = "Airbnb Accommodation"
        verbose_name_plural = "Airbnb Accommodations"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - ${self.price_per_night}/night"


class TourHeroSlide(models.Model):
    """Hero slides specifically for Tour/home-tour page"""
    SLIDE_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Video'),
    ]
    
    title = models.CharField(max_length=200, help_text="Main headline")
    subtitle = models.CharField(max_length=200, blank=True, help_text="Subtitle or tagline")
    description = models.TextField(blank=True, help_text="Detailed description")
    
    # Media Content
    slide_type = models.CharField(max_length=10, choices=SLIDE_TYPE_CHOICES, default='image', help_text="Choose between image or video background")
    background_image = models.ImageField(upload_to='tour/hero/', blank=True, null=True, help_text="Hero background image (for image slides)")
    background_video = models.FileField(upload_to='tour/hero/videos/', blank=True, null=True, help_text="Hero background video (for video slides)")
    
    # Button Configuration
    primary_button_text = models.CharField(max_length=50, default='Book Tour')
    primary_button_link = models.CharField(max_length=200, blank=True)
    secondary_button_text = models.CharField(max_length=50, blank=True)
    secondary_button_link = models.CharField(max_length=200, blank=True)
    
    # Display Settings
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Tour Hero Slide"
        verbose_name_plural = "Tour Hero Slides"
    
    def __str__(self):
        return f"Tour Hero Slide: {self.title}"


class TourDestination(models.Model):
    """Featured destinations specifically for Tour packages"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    
    # Description and Details
    description = models.TextField(help_text="Destination description")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Images
    main_image = models.ImageField(upload_to='tour/destinations/', help_text="Main destination image")
    
    # Tour Information
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting tour price")
    tour_count = models.PositiveIntegerField(default=0, help_text="Number of available tours")
    
    # Additional Info
    best_time_to_visit = models.CharField(max_length=100, blank=True)
    popular_activities = models.TextField(blank=True, help_text="Popular activities, one per line")
    
    # Settings
    featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tour Destination"
        verbose_name_plural = "Tour Destinations"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{self.city}")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name}, {self.city}"


class TourCategory(models.Model):
    """Tour categories/types for organizing tour packages"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField()
    short_description = models.CharField(max_length=200, help_text="Brief description for cards")
    
    # Images and Icons
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class (e.g., fa-mountain)")
    image = models.ImageField(upload_to='tour/categories/', help_text="Category image")
    
    # Category Details
    features = models.TextField(blank=True, help_text="Key features, one per line")
    price_range = models.CharField(max_length=100, blank=True, help_text="e.g., '$100 - $500'")
    
    # Settings
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tour Category"
        verbose_name_plural = "Tour Categories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class TourAboutSection(models.Model):
    """About section specifically for Tour/home-tour page"""
    subtitle = models.CharField(max_length=200, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    
    # Images
    image1 = models.ImageField(upload_to='tour/about/', help_text="First about image")
    image2 = models.ImageField(upload_to='tour/about/', blank=True, null=True, help_text="Second about image")
    image3 = models.ImageField(upload_to='tour/about/', blank=True, null=True, help_text="Third about image")
    video_url = models.URLField(blank=True, help_text="YouTube or Vimeo URL")
    
    # Features
    feature1_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature1_title = models.CharField(max_length=100, blank=True)
    feature1_description = models.TextField(blank=True)
    
    feature2_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature2_title = models.CharField(max_length=100, blank=True)
    feature2_description = models.TextField(blank=True)
    
    feature3_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature3_title = models.CharField(max_length=100, blank=True)
    feature3_description = models.TextField(blank=True)
    
    # Button
    button_text = models.CharField(max_length=50, default='Learn More')
    button_link = models.CharField(max_length=200, blank=True)
    
    # Settings
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Tour About Section"
        verbose_name_plural = "Tour About Sections"
    
    def __str__(self):
        return f"Tour About Section: {self.title}"


class TourGallery(models.Model):
    """Gallery images for Tour packages"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='tour/gallery/')
    destination = models.ForeignKey(TourDestination, on_delete=models.CASCADE, blank=True, null=True)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, blank=True, null=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Tour Gallery"
        verbose_name_plural = "Tour Gallery"
    
    def __str__(self):
        return self.title


class TourGuideProfile(models.Model):
    """Tour guides specifically for Tour packages"""
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=100, help_text="Job title/position")
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='tour/guides/')
    
    # Contact Information
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Social Media
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    
    # Professional Details
    experience_years = models.PositiveIntegerField(default=0)
    specialties = models.CharField(max_length=500, blank=True, help_text="Specialization areas, comma-separated")
    languages = models.CharField(max_length=200, blank=True, help_text="Languages spoken, comma-separated")
    tour_categories = models.ManyToManyField(TourCategory, related_name='tour_guides', blank=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tour Guide Profile"
        verbose_name_plural = "Tour Guide Profiles"
    
    def __str__(self):
        return f"{self.name} - {self.position}"


class TourService(models.Model):
    """Services offered for Tour packages"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    
    # Visual
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    image = models.ImageField(upload_to='tour/services/', blank=True, null=True)
    
    # Service Details
    features = models.TextField(blank=True, help_text="Service features, one per line")
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Settings
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tour Service"
        verbose_name_plural = "Tour Services"
    
    def __str__(self):
        return self.name


class TourTestimonial(models.Model):
    """Customer testimonials for Tour packages"""
    customer_name = models.CharField(max_length=200)
    customer_title = models.CharField(max_length=200, blank=True, help_text="Job title or description")
    customer_image = models.ImageField(upload_to='tour/testimonials/', blank=True, null=True)
    
    # Testimonial Content
    testimonial_text = models.TextField()
    rating = models.PositiveIntegerField(default=5, choices=[(i, i) for i in range(1, 6)], help_text="Rating out of 5")
    
    # Tour Details
    tour_taken = models.ForeignKey(Tour, on_delete=models.SET_NULL, blank=True, null=True)
    tour_destination = models.CharField(max_length=200, blank=True)
    tour_date = models.DateField(blank=True, null=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Tour Testimonial"
        verbose_name_plural = "Tour Testimonials"
    
    def __str__(self):
        return f"Testimonial by {self.customer_name}"


class SiteSettings(models.Model):
    """Site-wide settings and content"""
    site_name = models.CharField(max_length=200, default="Tourm")
    site_tagline = models.CharField(max_length=300, blank=True)
    site_description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    footer_logo = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)
    
    # Contact Information
    contact_phone_1 = models.CharField(max_length=20, blank=True)
    contact_phone_2 = models.CharField(max_length=20, blank=True)
    contact_email_1 = models.EmailField(blank=True)
    contact_email_2 = models.EmailField(blank=True)
    contact_address = models.TextField(blank=True)
    
    # Business Hours
    business_hours = models.CharField(max_length=200, default="Sun to Friday: 8.00 am - 7.00 pm")
    
    # Social Media Links
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    whatsapp_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    
    # Newsletter
    newsletter_title = models.CharField(max_length=200, default="Get updated the latest newsletter")
    newsletter_description = models.TextField(blank=True)
    
    # Footer Content
    footer_about_text = models.TextField(blank=True)
    footer_copyright = models.CharField(max_length=200, default="Copyright 2025 Tourm. All Rights Reserved.")
    
    # SEO Settings
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Site Settings"

    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and SiteSettings.objects.exists():
            raise ValueError('Site settings already exist. Please edit the existing settings.')
        super().save(*args, **kwargs)


class Navigation(models.Model):
    """Navigation menu items for website header"""
    LINK_TYPE_CHOICES = [
        ('internal', 'Internal Link'),
        ('external', 'External Link'),
        ('dropdown', 'Dropdown Menu'),
    ]
    
    title = models.CharField(max_length=100, help_text="Menu item title")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    link_type = models.CharField(max_length=20, choices=LINK_TYPE_CHOICES, default='internal')
    url = models.CharField(max_length=200, blank=True, help_text="URL for the menu item (leave blank for dropdown)")
    parent = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='children', help_text="Parent menu item for dropdown")
    
    # Icons and styling
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class (optional)")
    css_class = models.CharField(max_length=100, blank=True, help_text="Additional CSS classes")
    
    # Display settings
    order = models.PositiveIntegerField(default=0, help_text="Display order in menu")
    is_active = models.BooleanField(default=True)
    open_in_new_tab = models.BooleanField(default=False, help_text="Open link in new tab")
    
    # Special features
    highlight = models.BooleanField(default=False, help_text="Highlight this menu item (e.g., different color)")
    show_badge = models.BooleanField(default=False, help_text="Show badge/indicator")
    badge_text = models.CharField(max_length=20, blank=True, help_text="Badge text (e.g., 'New', 'Hot')")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Navigation Item"
        verbose_name_plural = "Navigation Items"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def __str__(self):
        if self.parent:
            return f"{self.parent.title} > {self.title}"
        return self.title
    
    def is_dropdown(self):
        return self.link_type == 'dropdown' or self.children.exists()
    
    def get_children(self):
        return self.children.filter(is_active=True).order_by('order')


class AccommodationType(models.Model):
    """Types of accommodations (Apartment, House, Villa, etc.)"""
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Apartment, House, Villa, Studio")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, help_text="Description of the accommodation type")
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order in dropdown")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Accommodation Type"
        verbose_name_plural = "Accommodation Types"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Amenity(models.Model):
    """Accommodation amenities (WiFi, Kitchen, Pool, etc.)"""
    name = models.CharField(max_length=100, unique=True)
    icon_class = models.CharField(max_length=100, blank=True, help_text="FontAwesome icon class")
    category = models.CharField(max_length=50, choices=[
        ('basic', 'Basic'),
        ('kitchen', 'Kitchen'),
        ('bathroom', 'Bathroom'),
        ('entertainment', 'Entertainment'),
        ('outdoor', 'Outdoor'),
        ('safety', 'Safety & Security'),
        ('accessibility', 'Accessibility'),
        ('other', 'Other')
    ], default='basic')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'order', 'name']
        verbose_name_plural = "Amenities"

    def __str__(self):
        return self.name


class Accommodation(models.Model):
    """Airbnb-style accommodations"""
    # Basic Information
    name = models.CharField(max_length=200, help_text="Property name/title")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    accommodation_type = models.ForeignKey(AccommodationType, on_delete=models.CASCADE, related_name='accommodations')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='accommodations')
    description = models.TextField(help_text="Full property description")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Host Information
    host_name = models.CharField(max_length=100)
    host_image = models.ImageField(upload_to='hosts/', blank=True, null=True)
    host_bio = models.TextField(blank=True)
    host_response_rate = models.PositiveIntegerField(default=100, help_text="Response rate percentage")
    host_response_time = models.CharField(max_length=50, default="Within an hour")
    host_verified = models.BooleanField(default=False)
    
    # Location Details
    address = models.TextField()
    neighborhood = models.CharField(max_length=200, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    # Property Details
    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.DecimalField(max_digits=3, decimal_places=1, default=1.0)
    beds = models.PositiveIntegerField(default=1)
    max_guests = models.PositiveIntegerField(default=2)
    property_size = models.PositiveIntegerField(blank=True, null=True, help_text="Size in square meters")
    
    # Images
    main_image = models.ImageField(upload_to='accommodations/', help_text="Main property image")
    
    # Pricing
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    cleaning_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    service_fee_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Service fee as percentage")
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Booking Rules
    min_nights = models.PositiveIntegerField(default=1)
    max_nights = models.PositiveIntegerField(default=365)
    check_in_time_start = models.TimeField(default='15:00')
    check_in_time_end = models.TimeField(default='22:00')
    check_out_time = models.TimeField(default='11:00')
    instant_book = models.BooleanField(default=False)
    
    # Policies
    cancellation_policy = models.CharField(max_length=20, choices=[
        ('flexible', 'Flexible'),
        ('moderate', 'Moderate'),
        ('strict', 'Strict'),
        ('super_strict_30', 'Super Strict 30'),
        ('super_strict_60', 'Super Strict 60')
    ], default='moderate')
    house_rules = models.TextField(blank=True)
    additional_info = models.TextField(blank=True)
    
    # Amenities
    amenities = models.ManyToManyField(Amenity, related_name='accommodations', blank=True)
    
    # Statistics
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    booking_count = models.PositiveIntegerField(default=0)
    
    # Settings
    featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    verified = models.BooleanField(default=False, help_text="Property verified by admin")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-rating', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_total_price(self, nights=1):
        """Calculate total price for given number of nights"""
        base_price = self.price_per_night * nights
        service_fee = base_price * (self.service_fee_percentage / 100)
        return base_price + self.cleaning_fee + service_fee + self.security_deposit

    def get_base_price(self, nights=1):
        """Get base price without fees"""
        return self.price_per_night * nights

    def is_available(self, check_in, check_out):
        """Check if accommodation is available for given dates"""
        from datetime import datetime
        if isinstance(check_in, str):
            check_in = datetime.strptime(check_in, '%Y-%m-%d').date()
        if isinstance(check_out, str):
            check_out = datetime.strptime(check_out, '%Y-%m-%d').date()
        
        nights = (check_out - check_in).days
        if nights < self.min_nights or nights > self.max_nights:
            return False
        
        # Check for existing bookings
        overlapping_bookings = self.bookings.filter(
            status__in=['confirmed', 'checked_in'],
            check_out__gt=check_in,
            check_in__lt=check_out
        )
        return not overlapping_bookings.exists()

    def __str__(self):
        return f"{self.name} - {self.destination.city}"


class AccommodationImage(models.Model):
    """Additional images for accommodations"""
    accommodation = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='accommodations/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    room_type = models.CharField(max_length=50, choices=[
        ('bedroom', 'Bedroom'),
        ('bathroom', 'Bathroom'),
        ('kitchen', 'Kitchen'),
        ('living', 'Living Room'),
        ('dining', 'Dining Room'),
        ('exterior', 'Exterior'),
        ('amenity', 'Amenity'),
        ('other', 'Other')
    ], default='other')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.accommodation.name} - {self.room_type}"


class AccommodationBooking(models.Model):
    """Accommodation bookings"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('paid', 'Paid'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded')
    ]
    
    # Booking Details
    booking_reference = models.CharField(max_length=20, unique=True, editable=False)
    accommodation = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='bookings')
    
    # Guest Information
    guest_name = models.CharField(max_length=200)
    guest_email = models.EmailField()
    guest_phone = models.CharField(max_length=20, blank=True)
    guest_count = models.PositiveIntegerField(default=1)
    adults = models.PositiveIntegerField(default=1)
    children = models.PositiveIntegerField(default=0)
    
    # Dates
    check_in = models.DateField()
    check_out = models.DateField()
    nights = models.PositiveIntegerField()
    
    # Pricing
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    cleaning_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    service_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    security_deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Status and Communication
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    host_notes = models.TextField(blank=True)
    admin_notes = models.TextField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    confirmed_at = models.DateTimeField(blank=True, null=True)
    cancelled_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Accommodation Booking"
        verbose_name_plural = "Accommodation Bookings"

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            import random, string
            self.booking_reference = 'AB' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        
        # Calculate nights if not set
        if not self.nights:
            self.nights = (self.check_out - self.check_in).days
        
        # Calculate prices if not set
        if not self.base_price:
            self.base_price = self.accommodation.get_base_price(self.nights)
        if not self.total_price:
            self.total_price = self.accommodation.get_total_price(self.nights)
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_reference} - {self.accommodation.name} ({self.guest_name})"

    def get_guest_count_display(self):
        if self.children > 0:
            return f"{self.adults} adults, {self.children} children"
        return f"{self.adults} guests"


# Air Ticket Models (for home-agency page)
class AirTicketHeroSlide(models.Model):
    """Hero slides for Air Ticket agency page"""
    SLIDE_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Video'),
    ]
    
    title = models.CharField(max_length=200, help_text="Main headline")
    subtitle = models.CharField(max_length=200, blank=True, help_text="Subtitle or tagline")
    description = models.TextField(blank=True, help_text="Detailed description")
    
    # Media Content
    slide_type = models.CharField(max_length=10, choices=SLIDE_TYPE_CHOICES, default='image', help_text="Choose between image or video background")
    background_image = models.ImageField(upload_to='airticket/hero/', blank=True, null=True, help_text="Hero background image (for image slides)")
    background_video = models.FileField(upload_to='airticket/hero/videos/', blank=True, null=True, help_text="Hero background video (for video slides)")
    
    # Button Configuration
    primary_button_text = models.CharField(max_length=50, default='Book Flight')
    primary_button_link = models.CharField(max_length=200, blank=True)
    secondary_button_text = models.CharField(max_length=50, blank=True)
    secondary_button_link = models.CharField(max_length=200, blank=True)
    
    # Display Settings
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Air Ticket Hero Slide"
        verbose_name_plural = "Air Ticket Hero Slides"
    
    def __str__(self):
        return f"Hero Slide: {self.title}"


class AirTicketSubHeroSlide(models.Model):
    """Sub Hero/Advertisement slides for Air Ticket agency page"""
    
    title = models.CharField(max_length=200, help_text="Advertisement title")
    description = models.CharField(max_length=300, blank=True, help_text="Brief description or tagline")
    
    # Media Content
    image = models.ImageField(upload_to='airticket/subhero/', help_text="Advertisement image")
    
    # Link Configuration
    link_url = models.CharField(max_length=500, blank=True, help_text="Link when clicked")
    link_text = models.CharField(max_length=50, blank=True, help_text="Call to action text (e.g., 'Learn More', 'Book Now')")
    
    # Display Settings
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Air Ticket Sub Hero Slide"
        verbose_name_plural = "Air Ticket Sub Hero Slides"
    
    def __str__(self):
        return f"Sub Hero Slide: {self.title}"


class AirTicketDestination(models.Model):
    """Flight destinations for Air Ticket agency"""
    DESTINATION_TYPE_CHOICES = [
        ('domestic', 'Domestic'),
        ('international', 'International'),
        ('popular', 'Popular'),
        ('business', 'Business'),
        ('holiday', 'Holiday'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    airport_code = models.CharField(max_length=10, help_text="IATA airport code (e.g., JFK, LHR)")
    
    # Description and Details
    description = models.TextField(help_text="Destination description")
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Images
    main_image = models.ImageField(upload_to='airticket/destinations/', help_text="Main destination image")
    
    # Flight Information
    destination_type = models.CharField(max_length=20, choices=DESTINATION_TYPE_CHOICES, default='domestic')
    average_flight_time = models.CharField(max_length=50, blank=True, help_text="e.g., '3h 45m'")
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting flight price")
    
    # Additional Info
    best_time_to_visit = models.CharField(max_length=100, blank=True)
    popular_airlines = models.TextField(blank=True, help_text="Popular airlines for this route")
    
    # Settings
    featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Air Ticket Destination"
        verbose_name_plural = "Air Ticket Destinations"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{self.city}")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name}, {self.city} ({self.airport_code})"


class AirTicketCategory(models.Model):
    """Flight categories/services for Air Ticket agency"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField()
    short_description = models.CharField(max_length=200, help_text="Brief description for cards")
    
    # Images and Icons
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class (e.g., fa-plane)")
    image = models.ImageField(upload_to='airticket/categories/', help_text="Category image")
    
    # Category Details
    features = models.TextField(blank=True, help_text="Key features, one per line")
    price_range = models.CharField(max_length=100, blank=True, help_text="e.g., '$200 - $800'")
    
    # Settings
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Air Ticket Category"
        verbose_name_plural = "Air Ticket Categories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class AirTicketAboutSection(models.Model):
    """About section for Air Ticket agency page"""
    subtitle = models.CharField(max_length=200, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    
    # Images
    image1 = models.ImageField(upload_to='airticket/about/', help_text="First about image")
    image2 = models.ImageField(upload_to='airticket/about/', blank=True, null=True, help_text="Second about image")
    image3 = models.ImageField(upload_to='airticket/about/', blank=True, null=True, help_text="Third about image")
    video_url = models.URLField(blank=True, help_text="YouTube or Vimeo URL")
    
    # Features
    feature1_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature1_title = models.CharField(max_length=100, blank=True)
    feature1_description = models.TextField(blank=True)
    
    feature2_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature2_title = models.CharField(max_length=100, blank=True)
    feature2_description = models.TextField(blank=True)
    
    feature3_icon = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    feature3_title = models.CharField(max_length=100, blank=True)
    feature3_description = models.TextField(blank=True)
    
    # Button
    button_text = models.CharField(max_length=50, default='Learn More')
    button_link = models.CharField(max_length=200, blank=True)
    
    # Settings
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Air Ticket About Section"
        verbose_name_plural = "Air Ticket About Sections"
    
    def __str__(self):
        return f"About Section: {self.title}"


class AirTicketTourSection(models.Model):
    """Tour experience section for Air Ticket agency page"""
    subtitle = models.CharField(max_length=200, default="Best Experience", help_text="Section subtitle")
    title = models.CharField(max_length=200, default="Amazing Travel Experience", help_text="Section main title")
    description = models.TextField(blank=True, help_text="Optional section description")
    
    # Background
    background_image = models.ImageField(upload_to='airticket/tour_section/', blank=True, null=True, help_text="Background image for the tour section")
    
    # Tab Settings
    show_tour_packages = models.BooleanField(default=True, help_text="Show Tour Package tab")
    show_hotels = models.BooleanField(default=True, help_text="Show Hotel tab")
    show_transport = models.BooleanField(default=True, help_text="Show Transport tab")
    
    # Tab Labels
    tour_tab_label = models.CharField(max_length=50, default="Tour Package", help_text="Label for tour packages tab")
    hotel_tab_label = models.CharField(max_length=50, default="Hotel", help_text="Label for hotel tab")
    transport_tab_label = models.CharField(max_length=50, default="Transport", help_text="Label for transport tab")
    
    # Settings
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Air Ticket Tour Section"
        verbose_name_plural = "Air Ticket Tour Section"
    
    def __str__(self):
        return f"Tour Section: {self.title}"


class AirTicketTour(models.Model):
    """Flight packages/tours for Air Ticket agency"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    destinations = models.ManyToManyField(AirTicketDestination, related_name='tours')
    tour_type = models.ForeignKey(TourType, on_delete=models.PROTECT, related_name="airticket_tours", help_text="Tour type category")
    
    # Description
    description = models.TextField()
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    
    # Images
    main_image = models.ImageField(upload_to='airticket/tours/')
    
    # Package Details
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_days = models.PositiveIntegerField()
    max_passengers = models.PositiveIntegerField(default=2)
    
    # Package Includes
    includes = models.TextField(help_text="What's included, one item per line")
    excludes = models.TextField(blank=True, help_text="What's not included, one item per line")
    
    # Settings
    featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-featured', '-created_at']
        verbose_name = "Air Ticket Tour Package"
        verbose_name_plural = "Air Ticket Tour Packages"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class AirTicketGallery(models.Model):
    """Gallery images for Air Ticket agency"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='airticket/gallery/')
    destination = models.ForeignKey(AirTicketDestination, on_delete=models.CASCADE, blank=True, null=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Air Ticket Gallery"
        verbose_name_plural = "Air Ticket Gallery"
    
    def __str__(self):
        return self.title


class AirTicketAgent(models.Model):
    """Travel agents for Air Ticket agency"""
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=100, help_text="Job title/position")
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='airticket/agents/')
    
    # Contact Information
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Social Media
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    
    # Professional Details
    experience_years = models.PositiveIntegerField(default=0)
    specialties = models.CharField(max_length=500, blank=True, help_text="Specialization areas, comma-separated")
    languages = models.CharField(max_length=200, blank=True, help_text="Languages spoken, comma-separated")
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Air Ticket Agent"
        verbose_name_plural = "Air Ticket Agents"
    
    def __str__(self):
        return f"{self.name} - {self.position}"


class AirTicketService(models.Model):
    """Services offered by Air Ticket agency"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    
    # Visual
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS icon class")
    image = models.ImageField(upload_to='airticket/services/', blank=True, null=True)
    
    # Service Details
    features = models.TextField(blank=True, help_text="Service features, one per line")
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Settings
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Air Ticket Service"
        verbose_name_plural = "Air Ticket Services"
    
    def __str__(self):
        return self.name


class AirTicketContact(models.Model):
    """Contact information for Air Ticket agency"""
    title = models.CharField(max_length=200, default='Contact Us')
    subtitle = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    
    # Contact Details
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    office_hours = models.CharField(max_length=200, blank=True, help_text="e.g., Mon-Fri 9AM-6PM")
    
    # Images
    contact_image = models.ImageField(upload_to='airticket/contact/', blank=True, null=True)
    
    # Settings
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Air Ticket Contact"
        verbose_name_plural = "Air Ticket Contact"
    
    def __str__(self):
        return self.title


class AirTicketTestimonial(models.Model):
    """Customer testimonials for Air Ticket agency"""
    customer_name = models.CharField(max_length=200)
    customer_title = models.CharField(max_length=200, blank=True, help_text="Job title or description")
    customer_image = models.ImageField(upload_to='airticket/testimonials/', blank=True, null=True)
    
    # Testimonial Content
    testimonial_text = models.TextField()
    rating = models.PositiveIntegerField(default=5, choices=[(i, i) for i in range(1, 6)], help_text="Rating out of 5")
    
    # Trip Details
    trip_destination = models.CharField(max_length=200, blank=True)
    trip_date = models.DateField(blank=True, null=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Air Ticket Testimonial"
        verbose_name_plural = "Air Ticket Testimonials"
    
    def __str__(self):
        return f"Testimonial by {self.customer_name}"


class AirTicketBrand(models.Model):
    """Partner airlines and brands for Air Ticket agency"""
    name = models.CharField(max_length=200)
    logo_image = models.ImageField(upload_to='airticket/brands/')
    website_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    
    # Brand Details
    brand_type = models.CharField(max_length=50, choices=[
        ('airline', 'Airline'),
        ('hotel', 'Hotel Chain'),
        ('partner', 'Travel Partner'),
        ('sponsor', 'Sponsor'),
    ], default='airline')
    
    # Settings
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Air Ticket Brand"
        verbose_name_plural = "Air Ticket Brands"
    
    def __str__(self):
        return self.name


class AirTicketBlogPost(models.Model):
    """Blog posts for Air Ticket agency"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    excerpt = models.CharField(max_length=400, help_text="Brief summary for cards")
    content = models.TextField()
    
    # Images
    featured_image = models.ImageField(upload_to='airticket/blog/')
    
    # Author and Category
    author = models.CharField(max_length=200, default='Admin')
    category = models.CharField(max_length=100, choices=[
        ('travel_tips', 'Travel Tips'),
        ('destinations', 'Destinations'),
        ('airline_news', 'Airline News'),
        ('deals', 'Deals & Offers'),
        ('guides', 'Travel Guides'),
    ], default='travel_tips')
    
    # Tags and SEO
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    meta_description = models.CharField(max_length=160, blank=True)
    
    # Settings
    featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    views_count = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-published_at']
        verbose_name = "Air Ticket Blog Post"
        verbose_name_plural = "Air Ticket Blog Posts"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title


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


class AboutPage(models.Model):
    """Dedicated About Us page content - separate from homepage about sections"""
    
    # Hero Section
    hero_title = models.CharField(max_length=200, default="About Us")
    hero_subtitle = models.CharField(max_length=300, blank=True)
    hero_description = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to='about_page/', help_text="Hero background image", blank=True, null=True)
    
    # Main Content
    main_title = models.CharField(max_length=200, default="Our Story")
    main_content = models.TextField(help_text="Main about content")
    
    # Company Info
    company_name = models.CharField(max_length=100, default="Your Company Name")
    established_year = models.PositiveIntegerField(blank=True, null=True)
    mission_statement = models.TextField(blank=True)
    vision_statement = models.TextField(blank=True)
    
    # Images
    about_image1 = models.ImageField(upload_to='about_page/', help_text="Primary about image", blank=True, null=True)
    about_image2 = models.ImageField(upload_to='about_page/', help_text="Secondary about image", blank=True, null=True)
    about_image3 = models.ImageField(upload_to='about_page/', help_text="Third about image", blank=True, null=True)
    
    # Statistics/Numbers
    years_experience = models.PositiveIntegerField(blank=True, null=True, help_text="Years of experience")
    happy_customers = models.PositiveIntegerField(blank=True, null=True)
    destinations_covered = models.PositiveIntegerField(blank=True, null=True)
    team_members = models.PositiveIntegerField(blank=True, null=True)
    
    # Values/Features
    value1_title = models.CharField(max_length=100, blank=True)
    value1_description = models.TextField(blank=True)
    value1_icon = models.CharField(max_length=100, blank=True, help_text="CSS class or icon name")
    
    value2_title = models.CharField(max_length=100, blank=True)
    value2_description = models.TextField(blank=True)
    value2_icon = models.CharField(max_length=100, blank=True, help_text="CSS class or icon name")
    
    value3_title = models.CharField(max_length=100, blank=True)
    value3_description = models.TextField(blank=True)
    value3_icon = models.CharField(max_length=100, blank=True, help_text="CSS class or icon name")
    
    # Contact/CTA
    cta_title = models.CharField(max_length=200, blank=True)
    cta_description = models.TextField(blank=True)
    cta_button_text = models.CharField(max_length=50, default="Contact Us")
    cta_button_link = models.CharField(max_length=200, default="/contact")
    
    # Meta
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "About Page"
        verbose_name_plural = "About Page"
    
    def __str__(self):
        return f"About Page - {self.hero_title}"
    
    def save(self, *args, **kwargs):
        # Ensure only one AboutPage instance exists
        if not self.pk and AboutPage.objects.exists():
            # Update existing instance instead of creating new one
            existing = AboutPage.objects.first()
            for field in self._meta.fields:
                if field.name not in ['id', 'created_at']:
                    setattr(existing, field.name, getattr(self, field.name))
            existing.save()
            self.pk = existing.pk
        else:
            super().save(*args, **kwargs)


# Flight-related models for dynamic content
class Airline(models.Model):
    """Airlines available for booking"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True, help_text="IATA airline code (e.g., EK for Emirates)")
    logo = models.ImageField(upload_to='airlines/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Airlines"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"


class FlightDestination(models.Model):
    """Popular flight destinations"""
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    airport_code = models.CharField(max_length=10, help_text="IATA airport code (e.g., DXB for Dubai)")
    image = models.ImageField(upload_to='flight_destinations/', blank=True, null=True)
    description = models.CharField(max_length=200, help_text="Short description like 'City of Gold'")
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting price in USD")
    flights_per_day = models.PositiveIntegerField(default=1, help_text="Average flights per day")
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Flight Destinations"
        ordering = ['city']

    def __str__(self):
        return f"{self.city}, {self.country} ({self.airport_code})"


class FlightOffer(models.Model):
    """Special flight offers and deals"""
    OFFER_STATUS_CHOICES = [
        ('active', 'Active'),
        ('expired', 'Expired'),
        ('draft', 'Draft'),
    ]

    title = models.CharField(max_length=200)
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE, related_name='offers')
    from_destination = models.ForeignKey(FlightDestination, on_delete=models.CASCADE, related_name='offers_from')
    to_destination = models.ForeignKey(FlightDestination, on_delete=models.CASCADE, related_name='offers_to')
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.PositiveIntegerField()
    duration = models.CharField(max_length=20, help_text="Flight duration like '14h 30m'")
    stops = models.CharField(max_length=50, default="Non-stop", help_text="Stop information")
    valid_until = models.DateField()
    status = models.CharField(max_length=10, choices=OFFER_STATUS_CHOICES, default='active')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Flight Offers"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - ${self.discounted_price}"

    def is_valid(self):
        return self.valid_until >= timezone.now().date() and self.status == 'active'


class FlightBanner(models.Model):
    """Banner content for flight page"""
    title = models.CharField(max_length=200, default="Find Your Perfect Flight")
    subtitle = models.TextField(default="Compare prices from hundreds of airlines and travel agents.")
    background_image = models.ImageField(upload_to='flight_banners/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Flight Banners"

    def __str__(self):
        return self.title


class FlightService(models.Model):
    """Services and features to highlight"""
    ICON_CHOICES = [
        ('fas fa-dollar-sign', 'Dollar Sign'),
        ('fas fa-clock', 'Clock'),
        ('fas fa-shield-alt', 'Shield'),
        ('fas fa-calendar-check', 'Calendar Check'),
        ('fas fa-award', 'Award'),
        ('fas fa-mobile-alt', 'Mobile'),
        ('fas fa-phone', 'Phone'),
        ('fas fa-headset', 'Headset'),
        ('fas fa-lock', 'Lock'),
        ('fas fa-star', 'Star'),
    ]

    COLOR_CHOICES = [
        ('primary', 'Primary (Blue)'),
        ('success', 'Success (Green)'),
        ('warning', 'Warning (Yellow)'),
        ('info', 'Info (Cyan)'),
        ('danger', 'Danger (Red)'),
        ('secondary', 'Secondary (Gray)'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='fas fa-star')
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, default='primary')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Flight Services"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class FlightStats(models.Model):
    """Statistics to display on flight page"""
    label = models.CharField(max_length=50)
    value = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Flight Statistics"
        ordering = ['order', 'label']

    def __str__(self):
        return f"{self.value} - {self.label}"


# ======================== CAR HIRE MODELS ========================

class CarHireCompany(models.Model):
    """Car hire companies/providers"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True, help_text="Company code (e.g., AVIS, HERTZ)")
    logo = models.ImageField(upload_to='car_companies/', blank=True, null=True)
    description = models.TextField(blank=True, help_text="Company description")
    website_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Companies"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"


class CarHireLocation(models.Model):
    """Popular car hire pickup/dropoff locations"""
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    airport_code = models.CharField(max_length=10, blank=True, help_text="Airport code if applicable (e.g., LHR)")
    location_type = models.CharField(max_length=20, choices=[
        ('airport', 'Airport'),
        ('city_center', 'City Center'),
        ('train_station', 'Train Station'),
        ('hotel', 'Hotel'),
        ('other', 'Other')
    ], default='airport')
    address = models.TextField(blank=True)
    image = models.ImageField(upload_to='car_locations/', blank=True, null=True)
    description = models.CharField(max_length=200, help_text="Short description")
    latitude = models.DecimalField(max_digits=10, decimal_places=8, blank=True, null=True)
    longitude = models.DecimalField(max_digits=11, decimal_places=8, blank=True, null=True)
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting daily price in USD")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Locations"
        ordering = ['city', 'country']

    def __str__(self):
        return f"{self.city}, {self.country}"


class CarHireOffer(models.Model):
    """Special car hire deals and offers"""
    OFFER_STATUS_CHOICES = [
        ('active', 'Active'),
        ('expired', 'Expired'),
        ('draft', 'Draft'),
    ]

    CAR_CATEGORY_CHOICES = [
        ('economy', 'Economy'),
        ('compact', 'Compact'),
        ('intermediate', 'Intermediate'),
        ('standard', 'Standard'),
        ('full_size', 'Full Size'),
        ('premium', 'Premium'),
        ('luxury', 'Luxury'),
        ('suv', 'SUV'),
        ('convertible', 'Convertible'),
        ('van', 'Van/Minivan'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    company = models.ForeignKey(CarHireCompany, on_delete=models.CASCADE, related_name='offers')
    location = models.ForeignKey(CarHireLocation, on_delete=models.CASCADE, related_name='offers')
    car_category = models.CharField(max_length=20, choices=CAR_CATEGORY_CHOICES, default='economy')
    car_model_example = models.CharField(max_length=100, help_text="e.g., 'Toyota Corolla or similar'")
    image = models.ImageField(upload_to='car_offers/', blank=True, null=True)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.PositiveIntegerField()
    price_unit = models.CharField(max_length=20, choices=[
        ('per_day', 'Per Day'),
        ('per_week', 'Per Week'),
        ('per_weekend', 'Per Weekend'),
    ], default='per_day')
    
    # Car features
    transmission = models.CharField(max_length=20, choices=[
        ('automatic', 'Automatic'),
        ('manual', 'Manual'),
    ], default='automatic')
    fuel_type = models.CharField(max_length=20, choices=[
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('electric', 'Electric'),
    ], default='petrol')
    passenger_capacity = models.PositiveIntegerField(default=4)
    luggage_capacity = models.PositiveIntegerField(default=2, help_text="Number of large suitcases")
    
    # Offer validity
    valid_until = models.DateField()
    status = models.CharField(max_length=10, choices=OFFER_STATUS_CHOICES, default='active')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Offers"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - ${self.discounted_price}/{self.price_unit}"

    def is_valid(self):
        from django.utils import timezone
        return self.valid_until >= timezone.now().date() and self.status == 'active'


class CarHireBanner(models.Model):
    """Banner content for car hire page"""
    title = models.CharField(max_length=200, default="Find Your Perfect Car Hire")
    subtitle = models.TextField(default="Compare prices from leading car rental companies worldwide.")
    description = models.TextField(blank=True, help_text="Additional description text")
    background_image = models.ImageField(upload_to='car_hire_banners/', blank=True, null=True)
    button_text = models.CharField(max_length=50, default="Search Cars", blank=True)
    button_link = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Banners"

    def __str__(self):
        return self.title


class CarHireService(models.Model):
    """Services and features to highlight for car hire"""
    ICON_CHOICES = [
        ('fas fa-car', 'Car'),
        ('fas fa-shield-alt', 'Shield/Insurance'),
        ('fas fa-clock', 'Clock/24-7'),
        ('fas fa-dollar-sign', 'Dollar/Price'),
        ('fas fa-map-marker-alt', 'Location'),
        ('fas fa-phone', 'Phone Support'),
        ('fas fa-award', 'Award/Quality'),
        ('fas fa-gas-pump', 'Fuel'),
        ('fas fa-cog', 'Settings/Service'),
        ('fas fa-users', 'Users/Group'),
        ('fas fa-key', 'Key/Easy'),
        ('fas fa-star', 'Star/Premium'),
    ]

    COLOR_CHOICES = [
        ('primary', 'Primary (Blue)'),
        ('success', 'Success (Green)'),
        ('warning', 'Warning (Yellow)'),
        ('info', 'Info (Cyan)'),
        ('danger', 'Danger (Red)'),
        ('secondary', 'Secondary (Gray)'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='fas fa-car')
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, default='primary')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Services"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class CarHireStats(models.Model):
    """Statistics to display on car hire page"""
    label = models.CharField(max_length=50)
    value = models.CharField(max_length=20)
    description = models.CharField(max_length=100, blank=True, help_text="Additional description")
    icon_class = models.CharField(max_length=50, default='fas fa-car', help_text="FontAwesome icon class")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Car Hire Statistics"
        ordering = ['order', 'label']

    def __str__(self):
        return f"{self.value} - {self.label}"

# Car Hire Models (for home-carhire page similar to Skyscanner)
class CarCategory(models.Model):
    """Car categories for rental (Economy, SUV, Luxury, etc.)"""
    CAR_SIZE_CHOICES = [
        ('mini', 'Mini'),
        ('economy', 'Economy'),
        ('compact', 'Compact'),
        ('intermediate', 'Intermediate'),
        ('standard', 'Standard'),
        ('full_size', 'Full Size'),
        ('premium', 'Premium'),
        ('luxury', 'Luxury'),
        ('suv', 'SUV'),
        ('convertible', 'Convertible'),
        ('van', 'Van'),
        ('truck', 'Truck'),
    ]
    
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    car_size = models.CharField(max_length=20, choices=CAR_SIZE_CHOICES)
    description = models.TextField()
    short_description = models.CharField(max_length=200)
    
    # Vehicle specifications
    typical_models = models.CharField(max_length=300, help_text="e.g., 'Toyota Camry or similar'")
    passenger_capacity = models.PositiveIntegerField(default=4)
    luggage_capacity = models.PositiveIntegerField(default=2, help_text="Number of large suitcases")
    doors = models.PositiveIntegerField(default=4)
    
    # Transmission and fuel
    transmission = models.CharField(max_length=20, choices=[
        ('manual', 'Manual'),
        ('automatic', 'Automatic'),
        ('both', 'Manual & Automatic')
    ], default='both')
    fuel_type = models.CharField(max_length=20, choices=[
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('electric', 'Electric')
    ], default='petrol')
    
    # Pricing and features
    base_price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    features = models.TextField(blank=True, help_text="Key features, one per line")
    
    # Images and icons
    icon_class = models.CharField(max_length=100, blank=True)
    main_image = models.ImageField(upload_to='car_hire/categories/')
    
    # Settings
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Car Category"
        verbose_name_plural = "Car Categories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} ({self.get_car_size_display()})"


class CarFeature(models.Model):
    """Features available for rental cars (GPS, Child Seat, etc.)"""
    FEATURE_TYPE_CHOICES = [
        ('included', 'Included'),
        ('optional', 'Optional Extra'),
        ('premium', 'Premium Feature'),
    ]
    
    name = models.CharField(max_length=100)
    feature_type = models.CharField(max_length=20, choices=FEATURE_TYPE_CHOICES)
    description = models.TextField()
    icon_class = models.CharField(max_length=100, blank=True)
    
    # Pricing for optional features
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_per_rental = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['feature_type', 'order', 'name']
        verbose_name = "Car Feature"
        verbose_name_plural = "Car Features"
    
    def __str__(self):
        return f"{self.name} ({self.get_feature_type_display()})"


class CarRentalLocation(models.Model):
    """Car rental pickup/dropoff locations"""
    LOCATION_TYPE_CHOICES = [
        ('airport', 'Airport'),
        ('city_center', 'City Center'),
        ('hotel', 'Hotel'),
        ('train_station', 'Train Station'),
        ('port', 'Port/Ferry'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    location_type = models.CharField(max_length=20, choices=LOCATION_TYPE_CHOICES)
    
    # Location details
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    address = models.TextField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    # Airport/station codes
    airport_code = models.CharField(max_length=10, blank=True, help_text="IATA code for airports")
    
    # Operating details
    opening_hours = models.TextField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField(blank=True)
    
    # Additional services
    shuttle_service = models.BooleanField(default=False)
    out_of_hours_return = models.BooleanField(default=False)
    
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['country', 'city', 'order', 'name']
        verbose_name = "Car Rental Location"
        verbose_name_plural = "Car Rental Locations"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.city}-{self.name}")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name}, {self.city}"


class CarRentalCompany(models.Model):
    """Car rental companies (Hertz, Avis, etc.)"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField()
    
    # Company details
    logo = models.ImageField(upload_to='car_hire/companies/')
    website_url = models.URLField(blank=True)
    customer_service_phone = models.CharField(max_length=20, blank=True)
    
    # Ratings and reviews
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    
    # Company policies
    minimum_age = models.PositiveIntegerField(default=21)
    young_driver_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    cancellation_policy = models.TextField(blank=True)
    
    # Available locations
    locations = models.ManyToManyField(CarRentalLocation, related_name='companies')
    
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-featured', '-rating', 'name']
        verbose_name = "Car Rental Company"
        verbose_name_plural = "Car Rental Companies"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class CarHire(models.Model):
    """Individual car rental offers (similar to Skyscanner results)"""
    FUEL_POLICY_CHOICES = [
        ('full_full', 'Full to Full'),
        ('full_empty', 'Full to Empty'),
        ('same_same', 'Same to Same'),
        ('prepaid', 'Prepaid Fuel'),
    ]
    
    MILEAGE_CHOICES = [
        ('unlimited', 'Unlimited'),
        ('limited', 'Limited'),
        ('per_km', 'Per KM Charge'),
    ]
    
    # Basic information
    car_category = models.ForeignKey(CarCategory, on_delete=models.CASCADE, related_name='car_hires')
    rental_company = models.ForeignKey(CarRentalCompany, on_delete=models.CASCADE, related_name='car_hires')
    
    # Vehicle details
    make_model = models.CharField(max_length=200, help_text="e.g., 'Toyota Camry or similar'")
    year = models.PositiveIntegerField(blank=True, null=True)
    license_plate = models.CharField(max_length=20, blank=True)
    
    # Availability and pricing
    pickup_location = models.ForeignKey(CarRentalLocation, on_delete=models.CASCADE, related_name='pickup_cars')
    dropoff_location = models.ForeignKey(CarRentalLocation, on_delete=models.CASCADE, related_name='dropoff_cars')
    
    base_price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    weekend_surcharge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Policies and terms
    fuel_policy = models.CharField(max_length=20, choices=FUEL_POLICY_CHOICES, default='full_full')
    mileage_policy = models.CharField(max_length=20, choices=MILEAGE_CHOICES, default='unlimited')
    mileage_limit = models.PositiveIntegerField(blank=True, null=True, help_text="Daily mileage limit if limited")
    per_km_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Insurance and extras
    basic_insurance_included = models.BooleanField(default=True)
    theft_protection = models.BooleanField(default=False)
    collision_damage_waiver = models.BooleanField(default=False)
    
    # Requirements
    minimum_age = models.PositiveIntegerField(default=21)
    credit_card_required = models.BooleanField(default=True)
    
    # Features and amenities
    features = models.ManyToManyField(CarFeature, related_name='car_hires', blank=True)
    
    # Images
    main_image = models.ImageField(upload_to='car_hire/vehicles/', blank=True, null=True)
    
    # Availability
    available_from = models.DateTimeField()
    available_until = models.DateTimeField()
    
    # Rating and reviews
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    
    # Settings
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    instant_confirmation = models.BooleanField(default=True)
    free_cancellation = models.BooleanField(default=True)
    cancellation_deadline_hours = models.PositiveIntegerField(default=24)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-featured', 'base_price_per_day', '-rating']
        verbose_name = "Car Hire"
        verbose_name_plural = "Car Hires"
    
    def get_total_price(self, days, extras=None):
        """Calculate total rental price including extras"""
        base_total = self.base_price_per_day * days
        
        if extras:
            for extra_id, quantity in extras.items():
                try:
                    feature = self.features.get(id=extra_id)
                    if feature.price_per_day > 0:
                        base_total += feature.price_per_day * days * quantity
                    elif feature.price_per_rental > 0:
                        base_total += feature.price_per_rental * quantity
                except CarFeature.DoesNotExist:
                    continue
        
        return base_total
    
    def is_available(self, pickup_date, dropoff_date):
        """Check if car is available for given dates"""
        from datetime import datetime
        
        if isinstance(pickup_date, str):
            pickup_date = datetime.strptime(pickup_date, '%Y-%m-%d')
        if isinstance(dropoff_date, str):
            dropoff_date = datetime.strptime(dropoff_date, '%Y-%m-%d')
        
        # Check basic availability window
        if pickup_date < self.available_from or dropoff_date > self.available_until:
            return False
        
        # Check for existing bookings
        overlapping_bookings = self.bookings.filter(
            status__in=['confirmed', 'active', 'completed'],
            dropoff_datetime__gt=pickup_date,
            pickup_datetime__lt=dropoff_date
        )
        
        return not overlapping_bookings.exists()
    
    def __str__(self):
        return f"{self.make_model} - {self.rental_company.name} ({self.pickup_location.city})"


class CarHireBooking(models.Model):
    """Car hire bookings"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('paid', 'Paid'),
        ('active', 'Active Rental'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
    
    DRIVER_LICENSE_COUNTRY_CHOICES = [
        ('US', 'United States'),
        ('GB', 'United Kingdom'),
        ('DE', 'Germany'),
        ('FR', 'France'),
        ('IT', 'Italy'),
        ('ES', 'Spain'),
        ('CA', 'Canada'),
        ('AU', 'Australia'),
        ('JP', 'Japan'),
        ('OTHER', 'Other'),
    ]
    
    # Booking reference
    booking_reference = models.CharField(max_length=20, unique=True, editable=False)
    
    # Car and rental details
    car_hire = models.ForeignKey(CarHire, on_delete=models.CASCADE, related_name='bookings')
    
    # Dates and times
    pickup_datetime = models.DateTimeField()
    dropoff_datetime = models.DateTimeField()
    rental_days = models.PositiveIntegerField()
    
    # Customer information
    primary_driver_name = models.CharField(max_length=200)
    primary_driver_email = models.EmailField()
    primary_driver_phone = models.CharField(max_length=20)
    primary_driver_age = models.PositiveIntegerField()
    driver_license_number = models.CharField(max_length=50)
    driver_license_country = models.CharField(max_length=10, choices=DRIVER_LICENSE_COUNTRY_CHOICES)
    driver_license_expiry = models.DateField()
    
    # Additional drivers
    additional_drivers = models.TextField(blank=True, help_text="JSON data for additional drivers")
    
    # Flight information (for airport pickups)
    flight_number = models.CharField(max_length=20, blank=True)
    flight_arrival_time = models.DateTimeField(blank=True, null=True)
    
    # Selected extras/features
    selected_extras = models.ManyToManyField(CarFeature, through='CarHireBookingExtra', blank=True)
    
    # Pricing breakdown
    base_rental_price = models.DecimalField(max_digits=10, decimal_places=2)
    extras_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    insurance_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    taxes_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Special requests and notes
    special_requests = models.TextField(blank=True)
    internal_notes = models.TextField(blank=True)
    
    # Status and timestamps
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    confirmed_at = models.DateTimeField(blank=True, null=True)
    cancelled_at = models.DateTimeField(blank=True, null=True)
    
    # Payment information
    payment_method = models.CharField(max_length=50, blank=True)
    payment_reference = models.CharField(max_length=100, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Car Hire Booking"
        verbose_name_plural = "Car Hire Bookings"
    
    def save(self, *args, **kwargs):
        if not self.booking_reference:
            import random, string
            self.booking_reference = 'CH' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        
        if not self.rental_days:
            self.rental_days = (self.dropoff_datetime.date() - self.pickup_datetime.date()).days
            if self.rental_days < 1:
                self.rental_days = 1
        
        super().save(*args, **kwargs)
    
    def get_driver_age_category(self):
        """Get driver age category for pricing"""
        if self.primary_driver_age < 25:
            return 'young'
        elif self.primary_driver_age > 65:
            return 'senior'
        else:
            return 'standard'
    
    def __str__(self):
        return f"{self.booking_reference} - {self.primary_driver_name} ({self.car_hire.make_model})"


class CarHireBookingExtra(models.Model):
    """Through model for booking extras"""
    booking = models.ForeignKey(CarHireBooking, on_delete=models.CASCADE)
    feature = models.ForeignKey(CarFeature, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        unique_together = ('booking', 'feature')
        verbose_name = "Booking Extra"
        verbose_name_plural = "Booking Extras"
    
    def save(self, *args, **kwargs):
        if not self.price_per_unit:
            if self.feature.price_per_day > 0:
                self.price_per_unit = self.feature.price_per_day
                self.total_price = self.price_per_unit * self.quantity * self.booking.rental_days
            else:
                self.price_per_unit = self.feature.price_per_rental
                self.total_price = self.price_per_unit * self.quantity
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.booking.booking_reference} - {self.feature.name} x{self.quantity}"


class CarHireImage(models.Model):
    """Additional images for car hire vehicles"""
    car_hire = models.ForeignKey(CarHire, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='car_hire/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    image_type = models.CharField(max_length=50, choices=[
        ('exterior', 'Exterior'),
        ('interior', 'Interior'),
        ('engine', 'Engine'),
        ('features', 'Features'),
        ('other', 'Other')
    ], default='exterior')
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Car Hire Image"
        verbose_name_plural = "Car Hire Images"
    
    def __str__(self):
        return f"{self.car_hire.make_model} - {self.image_type}"


class CarHireReview(models.Model):
    """Reviews for car hire experiences"""
    car_hire = models.ForeignKey(CarHire, on_delete=models.CASCADE, related_name='reviews')
    booking = models.ForeignKey(CarHireBooking, on_delete=models.CASCADE, blank=True, null=True)
    
    # Reviewer information
    reviewer_name = models.CharField(max_length=200)
    reviewer_email = models.EmailField()
    
    # Review content
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    
    # Detailed ratings
    cleanliness_rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], blank=True, null=True)
    comfort_rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], blank=True, null=True)
    value_rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], blank=True, null=True)
    service_rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], blank=True, null=True)
    
    # Review metadata
    rental_date = models.DateField()
    would_recommend = models.BooleanField(default=True)
    verified_booking = models.BooleanField(default=False)
    
    # Status
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ('car_hire', 'reviewer_email', 'booking')
        verbose_name = "Car Hire Review"
        verbose_name_plural = "Car Hire Reviews"
    
    def __str__(self):
        return f"{self.reviewer_name} - {self.rating}★ ({self.car_hire.make_model})"


class CarHireHeroSlide(models.Model):
    """Hero slides for car hire page"""
    title = models.CharField(max_length=200, default="Find Your Perfect Rental Car")
    subtitle = models.CharField(max_length=300, default="Compare prices from top rental companies")
    description = models.TextField(blank=True)
    
    background_image = models.ImageField(upload_to='car_hire/hero/')
    
    # Call-to-action buttons
    primary_button_text = models.CharField(max_length=50, default="Search Cars")
    primary_button_link = models.CharField(max_length=200, default="/car-hire/search")
    secondary_button_text = models.CharField(max_length=50, blank=True)
    secondary_button_link = models.CharField(max_length=200, blank=True)
    
    # Display settings
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Car Hire Hero Slide"
        verbose_name_plural = "Car Hire Hero Slides"
    
    def __str__(self):
        return f"Hero Slide: {self.title}"


class CarHireAboutSection(models.Model):
    """About section for car hire page"""
    subtitle = models.CharField(max_length=200, default="Why Choose Us")
    title = models.CharField(max_length=200, default="Your Trusted Car Rental Partner")
    description = models.TextField(default="We offer the best car rental deals from top companies worldwide.")
    
    # Images
    image1 = models.ImageField(upload_to='car_hire/about/', help_text="First about image")
    image2 = models.ImageField(upload_to='car_hire/about/', blank=True, null=True, help_text="Second about image")
    
    # Features
    feature1_icon = models.CharField(max_length=100, default="fas fa-car")
    feature1_title = models.CharField(max_length=100, default="Wide Selection")
    feature1_description = models.TextField(default="Choose from hundreds of vehicles from trusted rental companies.")
    
    feature2_icon = models.CharField(max_length=100, default="fas fa-dollar-sign")
    feature2_title = models.CharField(max_length=100, default="Best Prices")
    feature2_description = models.TextField(default="Compare prices and find the best deals on car rentals.")
    
    feature3_icon = models.CharField(max_length=100, default="fas fa-headset")
    feature3_title = models.CharField(max_length=100, default="24/7 Support")
    feature3_description = models.TextField(default="Get help whenever you need it with our round-the-clock support.")
    
    # Button
    button_text = models.CharField(max_length=50, default="Learn More")
    button_link = models.CharField(max_length=200, default="/about")
    
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Car Hire About Section"
        verbose_name_plural = "Car Hire About Sections"
    
    def __str__(self):
        return f"About Section: {self.title}"



# Enhanced BnB Air Models - Building on existing accommodation system

class BnBProperty(models.Model):
    """Enhanced BnB Property model building on existing Accommodation"""
    # Use existing AccommodationType and Amenity models
    accommodation = models.OneToOneField('Accommodation', on_delete=models.CASCADE, related_name='bnb_property', null=True, blank=True)
    
    # Additional BnB-specific fields
    title = models.CharField(max_length=250, blank=True, help_text="SEO-friendly title")
    full_description = models.TextField(blank=True, help_text="Extended description for BnB listing")
    
    # Enhanced location fields
    zip_code = models.CharField(max_length=20, blank=True)
    
    # Enhanced pricing
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Enhanced features
    free_cancellation = models.BooleanField(default=True)
    instant_booking = models.BooleanField(default=False)
    
    # Enhanced status
    availability_status = models.CharField(max_length=20, choices=[
        ('available', 'Available'),
        ('booked', 'Booked'),
        ('maintenance', 'Under Maintenance'),
        ('disabled', 'Disabled'),
    ], default='available')
    
    # Analytics
    total_bookings = models.PositiveIntegerField(default=0)
    last_booked = models.DateTimeField(null=True, blank=True)
    
    # SEO fields
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "BnB Property"
        verbose_name_plural = "BnB Properties"
        ordering = ['-created_at']

    def __str__(self):
        if self.accommodation:
            return f"BnB: {self.accommodation.name}"
        return f"BnB Property {self.id}"

    def get_discount_percentage(self):
        """Calculate discount percentage"""
        if self.accommodation and self.original_price and self.original_price > self.accommodation.price_per_night:
            return round((1 - float(self.accommodation.price_per_night) / float(self.original_price)) * 100)
        return 0


class BnBBooking(models.Model):
    """Enhanced booking system for BnB properties"""
    BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    booking_id = models.CharField(max_length=20, unique=True, editable=False)
    accommodation = models.ForeignKey('Accommodation', on_delete=models.CASCADE, related_name='bnb_bookings')
    
    # Booking Details (extending AccommodationBooking)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    adults = models.PositiveIntegerField(default=1)
    children = models.PositiveIntegerField(default=0)
    
    # Pricing
    nights = models.PositiveIntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    taxes = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Status and Guest Info
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    special_requests = models.TextField(blank=True)
    guest_name = models.CharField(max_length=200)
    guest_email = models.EmailField()
    guest_phone = models.CharField(max_length=20)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "BnB Booking"
        verbose_name_plural = "BnB Bookings"

    def __str__(self):
        return f"{self.booking_id} - {self.accommodation.name}"

    def save(self, *args, **kwargs):
        if not self.booking_id:
            import random
            self.booking_id = f"BNB{random.randint(100000, 999999)}"
        
        # Calculate nights and totals
        if self.check_in_date and self.check_out_date:
            self.nights = (self.check_out_date - self.check_in_date).days
            self.subtotal = self.accommodation.price_per_night * self.nights
            self.total_amount = self.subtotal + self.accommodation.cleaning_fee + self.taxes
        
        super().save(*args, **kwargs)

    @property
    def guests(self):
        return self.adults + self.children


class BnBReview(models.Model):
    """Enhanced reviews for BnB properties"""
    accommodation = models.ForeignKey('Accommodation', on_delete=models.CASCADE, related_name='bnb_reviews')
    guest_name = models.CharField(max_length=100)
    guest_email = models.EmailField()
    rating = models.PositiveIntegerField(choices=[
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ])
    title = models.CharField(max_length=200)
    comment = models.TextField()
    
    # Enhanced rating breakdown
    cleanliness_rating = models.PositiveIntegerField(default=5)
    location_rating = models.PositiveIntegerField(default=5)
    value_rating = models.PositiveIntegerField(default=5)
    communication_rating = models.PositiveIntegerField(default=5)
    
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "BnB Review"
        verbose_name_plural = "BnB Reviews"

    def __str__(self):
        return f"{self.accommodation.name} - {self.guest_name} ({self.rating}★)"


class BnBAvailabilityCalendar(models.Model):
    """Availability calendar for BnB properties"""
    accommodation = models.ForeignKey('Accommodation', on_delete=models.CASCADE, related_name='bnb_availability')
    date = models.DateField()
    is_available = models.BooleanField(default=True)
    price_override = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    minimum_nights_override = models.PositiveIntegerField(null=True, blank=True)
    notes = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['accommodation', 'date']
        ordering = ['date']
        verbose_name = "BnB Availability Calendar"
        verbose_name_plural = "BnB Availability Calendar"

    def __str__(self):
        return f"{self.accommodation.name} - {self.date} ({'Available' if self.is_available else 'Unavailable'})"


class BnBAnalytics(models.Model):
    """Analytics for BnB properties"""
    accommodation = models.OneToOneField('Accommodation', on_delete=models.CASCADE, related_name='bnb_analytics')
    
    # View Statistics
    total_views = models.PositiveIntegerField(default=0)
    unique_views = models.PositiveIntegerField(default=0)
    views_this_month = models.PositiveIntegerField(default=0)
    
    # Booking Statistics
    total_bookings = models.PositiveIntegerField(default=0)
    successful_bookings = models.PositiveIntegerField(default=0)
    cancelled_bookings = models.PositiveIntegerField(default=0)
    
    # Revenue
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    revenue_this_month = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    revenue_this_year = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    
    # Performance Metrics
    occupancy_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    average_daily_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "BnB Analytics"
        verbose_name_plural = "BnB Analytics"

    def __str__(self):
        return f"Analytics for {self.accommodation.name}"


class HotelBanner(models.Model):
    """Banner content for hotel/BnB page"""
    title = models.CharField(max_length=200, default="Find your perfect hotel")
    subtitle = models.TextField(default="Search and compare hotels from hundreds of travel sites")
    description = models.TextField(blank=True, help_text="Additional description text")
    background_image = models.ImageField(upload_to='hotel_banners/', blank=True, null=True)
    button_text = models.CharField(max_length=50, default="Search Hotels", blank=True)
    button_link = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Hotel Banners"

    def __str__(self):
        return self.title


class HotelService(models.Model):
    """Services and features to highlight for hotels"""
    ICON_CHOICES = [
        ('fas fa-bed', 'Bed/Hotel'),
        ('fas fa-wifi', 'WiFi'),
        ('fas fa-swimming-pool', 'Swimming Pool'),
        ('fas fa-parking', 'Parking'),
        ('fas fa-coffee', 'Breakfast'),
        ('fas fa-concierge-bell', 'Room Service'),
        ('fas fa-spa', 'Spa'),
        ('fas fa-dumbbell', 'Gym/Fitness'),
        ('fas fa-car', 'Airport Transfer'),
        ('fas fa-phone', 'Phone Support'),
        ('fas fa-award', 'Award/Quality'),
        ('fas fa-dollar-sign', 'Best Price'),
        ('fas fa-clock', 'Clock/24-7'),
        ('fas fa-star', 'Star/Premium'),
        ('fas fa-map-marker-alt', 'Location'),
    ]

    COLOR_CHOICES = [
        ('primary', 'Primary (Blue)'),
        ('success', 'Success (Green)'),
        ('warning', 'Warning (Yellow)'),
        ('danger', 'Danger (Red)'),
        ('info', 'Info (Cyan)'),
        ('light', 'Light (Gray)'),
        ('dark', 'Dark (Black)'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    short_description = models.CharField(max_length=200, blank=True, help_text="Brief description for cards")
    icon_class = models.CharField(max_length=50, choices=ICON_CHOICES, default='fas fa-bed')
    color_class = models.CharField(max_length=20, choices=COLOR_CHOICES, default='primary')
    is_active = models.BooleanField(default=True)
    featured = models.BooleanField(default=False, help_text="Show on homepage")
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Hotel Service"
        verbose_name_plural = "Hotel Services"

    def __str__(self):
        return self.title


class HotelStats(models.Model):
    """Statistics to display on hotel page"""
    label = models.CharField(max_length=50)
    value = models.CharField(max_length=20)
    description = models.CharField(max_length=100, blank=True, help_text="Additional description")
    icon_class = models.CharField(max_length=50, default='fas fa-bed', help_text="FontAwesome icon class")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Hotel Statistic"
        verbose_name_plural = "Hotel Statistics"

    def __str__(self):
        return f"{self.label}: {self.value}"
