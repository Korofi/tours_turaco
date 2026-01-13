from django.db import migrations, models
import django.db.models.deletion


def convert_service_types(apps, schema_editor):
    """Convert existing service_type CharField values to ServiceType FKs"""
    Service = apps.get_model('tourism', 'Service')
    ServiceType = apps.get_model('tourism', 'ServiceType')
    
    # Get the "Packages" ServiceType as default
    try:
        packages_type = ServiceType.objects.get(name="Packages")
    except ServiceType.DoesNotExist:
        # Create if doesn't exist
        packages_type = ServiceType.objects.create(name="Packages", order=3)
    
    # Map old values to new ServiceTypes
    type_mapping = {
        'guide': packages_type,
        'equipment': packages_type,
        'insurance': packages_type,
        'transport': packages_type,
        'other': packages_type,
        'booking': packages_type,
        'visa': packages_type,
    }
    
    # Update all services
    for service in Service.objects.all():
        service_type_obj = type_mapping.get(service.service_type, packages_type)
        service.service_type_temp = service_type_obj
        service.save(update_fields=['service_type_temp'])


def reverse_convert_service_types(apps, schema_editor):
    """Reverse the conversion"""
    Service = apps.get_model('tourism', 'Service')
    ServiceType = apps.get_model('tourism', 'ServiceType')
    
    # Map back to CharField values
    for service in Service.objects.all():
        if hasattr(service, 'service_type_temp') and service.service_type_temp:
            service.service_type = 'other'  # Default fallback
            service.save(update_fields=['service_type'])


class Migration(migrations.Migration):

    dependencies = [
        ('tourism', '0027_convert_tour_type_to_fk'),
    ]

    operations = [
        # Step 1: Add temporary ForeignKey field
        migrations.AddField(
            model_name='service',
            name='service_type_temp',
            field=models.ForeignKey(null=True, blank=True, on_delete=django.db.models.deletion.CASCADE, related_name='temp_services', to='tourism.servicetype'),
        ),
        
        # Step 2: Convert data
        migrations.RunPython(convert_service_types, reverse_convert_service_types),
        
        # Step 3: Remove old CharField
        migrations.RemoveField(
            model_name='service',
            name='service_type',
        ),
        
        # Step 4: Rename temp field to service_type
        migrations.RenameField(
            model_name='service',
            old_name='service_type_temp',
            new_name='service_type',
        ),
        
        # Step 5: Make the field required
        migrations.AlterField(
            model_name='service',
            name='service_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='services', to='tourism.servicetype'),
        ),
    ]
