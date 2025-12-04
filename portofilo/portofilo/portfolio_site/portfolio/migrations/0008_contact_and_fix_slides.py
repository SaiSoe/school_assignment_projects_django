# Generated manually

from django.db import migrations, models


def populate_slides_default(apps, schema_editor):
    """Set empty string for any NULL slides values"""
    Project = apps.get_model('portfolio', 'Project')
    Project.objects.filter(slides__isnull=True).update(slides='')
    Project.objects.filter(slides='').update(slides='')


def reverse_populate_slides(apps, schema_editor):
    """Reverse migration - no action needed"""
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0006_project_slides'),
    ]

    operations = [
        # First, populate any NULL values with empty string
        migrations.RunPython(populate_slides_default, reverse_populate_slides),
        # Then alter the field to have default value
        migrations.AlterField(
            model_name='project',
            name='slides',
            field=models.TextField(blank=True, default='', help_text='Project slides content'),
        ),
        # Create Contact model
        migrations.CreateModel(
            name='Contact',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('email', models.EmailField(max_length=254)),
                ('subject', models.CharField(max_length=200)),
                ('message', models.TextField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('is_read', models.BooleanField(default=False)),
            ],
            options={
                'verbose_name': 'Contact Message',
                'verbose_name_plural': 'Contact Messages',
                'ordering': ['-created_at'],
            },
        ),
    ]

