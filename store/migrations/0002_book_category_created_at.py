# Generated manually to align DB schema with current Book model.

import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models


def set_default_category(apps, schema_editor):
    Category = apps.get_model('store', 'Category')
    Book = apps.get_model('store', 'Book')

    default_category, _ = Category.objects.get_or_create(
        name='General',
        defaults={'description': 'Default category for existing books.'},
    )
    Book.objects.filter(category__isnull=True).update(category=default_category)


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='book',
            name='category',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                to='store.category',
            ),
        ),
        migrations.AddField(
            model_name='book',
            name='created_at',
            field=models.DateTimeField(
                auto_now_add=True,
                default=django.utils.timezone.now,
            ),
            preserve_default=False,
        ),
        migrations.RunPython(set_default_category, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='book',
            name='category',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='store.category',
            ),
        ),
    ]
