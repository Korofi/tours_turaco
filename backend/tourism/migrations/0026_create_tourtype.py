# Custom migration for TourType conversion
from django.db import migrations, models
from django.utils.text import slugify

def create_tour_types(apps, schema_editor):
    """Create initial TourType records from existing choices"""
    TourType = apps.get_model('tourism', 'TourType')
    
    # Original tour type choices
    tour_types = [
        ('adventure', 'Adventure', '🏔️', '#ff6b35'),
        ('cultural', 'Cultural', '🏛️', '#6b73ff'),
        ('wildlife', 'Wildlife', '🦁', '#4caf50'),
        ('beach', 'Beach', '🏖️', '#00bcd4'),
        ('city', 'City', '🏙️', '#607d8b'),
        ('mountain', 'Mountain', '⛰️', '#795548'),
        ('luxury', 'Luxury', '💎', '#e91e63'),
        ('budget', 'Budget', '💰', '#ff9800'),
        ('business', 'Business Travel', '💼', '#3f51b5'),
        ('vacation', 'Vacation Package', '🏝️', '#9c27b0'),
        ('group', 'Group Travel', '👥', '#673ab7'),
        ('honeymoon', 'Honeymoon Package', '💕', '#f44336'),
        ('family', 'Family Package', '👨‍👩‍👧‍👦', '#2196f3'),
        ('solo', 'Solo Travel', '🚶', '#009688'),
    ]
    
    for i, (slug, name, icon, color) in enumerate(tour_types):
        TourType.objects.create(
            name=name,
            slug=slug,
            icon=icon,
            color=color,
            order=i * 10,  # Leave space for manual reordering
            is_active=True,
            description=f"{name} tours and travel experiences"
        )

def reverse_tour_types(apps, schema_editor):
    """Remove all TourType records"""
    TourType = apps.get_model('tourism', 'TourType')
    TourType.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('tourism', '0025_bnbanalytics_bnbbooking_bnbproperty_bnbreview_and_more'),
    ]

    operations = [
        # Step 1: Create TourType model
        migrations.CreateModel(
            name='TourType',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text='Tour type name (e.g., Adventure, Cultural)', max_length=100, unique=True)),
                ('slug', models.SlugField(blank=True, max_length=100, unique=True)),
                ('description', models.TextField(blank=True, help_text='Description of this tour type')),
                ('icon', models.CharField(blank=True, help_text='CSS icon class or emoji', max_length=50)),
                ('color', models.CharField(default='#007bff', help_text='Hex color code for this type', max_length=7)),
                ('order', models.PositiveIntegerField(default=0, help_text='Display order (lower numbers first)')),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Tour Type',
                'verbose_name_plural': 'Tour Types',
                'ordering': ['order', 'name'],
            },
        ),
        # Step 2: Create initial TourType data
        migrations.RunPython(create_tour_types, reverse_tour_types),
    ]
