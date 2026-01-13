# Migration to convert tour_type CharField to ForeignKey
from django.db import migrations, models
import django.db.models.deletion

def convert_tour_types(apps, schema_editor):
    """Convert tour_type string values to TourType ForeignKey"""
    Tour = apps.get_model('tourism', 'Tour')
    AirTicketTour = apps.get_model('tourism', 'AirTicketTour')
    TourType = apps.get_model('tourism', 'TourType')
    
    # Create mapping of old string values to new TourType objects
    type_mapping = {}
    for tour_type in TourType.objects.all():
        type_mapping[tour_type.slug] = tour_type
    
    # Update Tour records
    for tour in Tour.objects.all():
        old_type = tour.tour_type
        if old_type in type_mapping:
            tour.tour_type_new = type_mapping[old_type]
            tour.save()
        else:
            # Default to first available tour type if mapping not found
            first_type = TourType.objects.first()
            if first_type:
                tour.tour_type_new = first_type
                tour.save()
    
    # Update AirTicketTour records
    for air_tour in AirTicketTour.objects.all():
        old_type = air_tour.tour_type
        if old_type in type_mapping:
            air_tour.tour_type_new = type_mapping[old_type]
            air_tour.save()
        else:
            # Default to first available tour type if mapping not found
            first_type = TourType.objects.first()
            if first_type:
                air_tour.tour_type_new = first_type
                air_tour.save()

def reverse_convert_tour_types(apps, schema_editor):
    """Reverse the conversion"""
    pass  # Cannot easily reverse this

class Migration(migrations.Migration):

    dependencies = [
        ('tourism', '0026_create_tourtype'),
    ]

    operations = [
        # Add temporary ForeignKey fields
        migrations.AddField(
            model_name='tour',
            name='tour_type_new',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='tours_new', to='tourism.tourtype'),
        ),
        migrations.AddField(
            model_name='airtickettour',
            name='tour_type_new',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='airticket_tours_new', to='tourism.tourtype'),
        ),
        # Convert the data
        migrations.RunPython(convert_tour_types, reverse_convert_tour_types),
        # Remove old CharField fields
        migrations.RemoveField(
            model_name='tour',
            name='tour_type',
        ),
        migrations.RemoveField(
            model_name='airtickettour',
            name='tour_type',
        ),
        # Rename new fields to replace old ones
        migrations.RenameField(
            model_name='tour',
            old_name='tour_type_new',
            new_name='tour_type',
        ),
        migrations.RenameField(
            model_name='airtickettour',
            old_name='tour_type_new',
            new_name='tour_type',
        ),
        # Make the fields required (remove null/blank)
        migrations.AlterField(
            model_name='tour',
            name='tour_type',
            field=models.ForeignKey(help_text='Tour type category', on_delete=django.db.models.deletion.PROTECT, related_name='tours', to='tourism.tourtype'),
        ),
        migrations.AlterField(
            model_name='airtickettour',
            name='tour_type',
            field=models.ForeignKey(help_text='Tour type category', on_delete=django.db.models.deletion.PROTECT, related_name='airticket_tours', to='tourism.tourtype'),
        ),
    ]
