from django.db import migrations


def normalize_datetime_fields(apps, schema_editor):
    connection = schema_editor.connection
    vendor = connection.vendor

    # Only perform robust type-based fixes on SQLite, where bad types may exist due to past defaults
    if vendor == 'sqlite':
        cursor = connection.cursor()

        # For each table/field, coerce obviously invalid values to CURRENT_TIMESTAMP
        fixes = [
            ('shop_cart', 'created_at'),
            ('shop_cart', 'updated_at'),
            ('shop_cart', 'date_added'),
            ('shop_order', 'created_at'),
            ('shop_product', 'created_at'),
            ('shop_product', 'updated_at'),
        ]

        for table_name, column_name in fixes:
            # Set to CURRENT_TIMESTAMP when value is NULL, non-text (e.g., integer), or not ISO-like 'YYYY-..'
            cursor.execute(
                f"""
                UPDATE {table_name}
                SET {column_name} = CURRENT_TIMESTAMP
                WHERE {column_name} IS NULL
                   OR typeof({column_name}) != 'text'
                   OR {column_name} NOT GLOB '____-__-__*';
                """
            )

    else:
        # For non-sqlite backends, conservatively ensure non-null values at least for NULLs
        # Using ORM here avoids backend-specific SQL; invalid non-NULL types are unlikely outside SQLite.
        from django.utils import timezone

        Cart = apps.get_model('shop', 'Cart')
        Order = apps.get_model('shop', 'Order')
        Product = apps.get_model('shop', 'Product')

        now = timezone.now()

        Cart.objects.filter(created_at__isnull=True).update(created_at=now)
        Cart.objects.filter(updated_at__isnull=True).update(updated_at=now)
        Cart.objects.filter(date_added__isnull=True).update(date_added=now)
        Order.objects.filter(created_at__isnull=True).update(created_at=now)
        Product.objects.filter(created_at__isnull=True).update(created_at=now)
        Product.objects.filter(updated_at__isnull=True).update(updated_at=now)


class Migration(migrations.Migration):
    dependencies = [
        ('shop', '0036_order_status'),
    ]

    operations = [
        migrations.RunPython(normalize_datetime_fields, migrations.RunPython.noop),
    ]



