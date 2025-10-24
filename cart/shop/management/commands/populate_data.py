from django.core.management.base import BaseCommand
from shop.models import Category, Product


class Command(BaseCommand):
    help = 'Populate database with sample categories and products'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting to populate data...'))

        # Create Categories
        categories_data = [
            {
                'name': 'Electronics',
                'discription': 'Latest electronic gadgets and devices including smartphones, laptops, tablets, and accessories.',
                'status': False,
            },
            {
                'name': 'Clothing',
                'discription': 'Fashionable clothing for men, women, and children. Trendy styles and comfortable wear.',
                'status': False,
            },
            {
                'name': 'Home & Kitchen',
                'discription': 'Everything you need for your home and kitchen. Quality products for better living.',
                'status': False,
            },
            {
                'name': 'Books',
                'discription': 'Wide collection of books including fiction, non-fiction, educational, and more.',
                'status': False,
            },
            {
                'name': 'Sports & Outdoors',
                'discription': 'Sports equipment, outdoor gear, fitness accessories, and athletic wear.',
                'status': False,
            },
            {
                'name': 'Beauty & Personal Care',
                'discription': 'Beauty products, skincare, cosmetics, and personal care essentials.',
                'status': False,
            },
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'discription': cat_data['discription'],
                    'status': cat_data['status'],
                }
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created category: {category.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'→ Category already exists: {category.name}'))

        # Create Products
        products_data = [
            # Electronics
            {
                'category': 'Electronics',
                'name': 'iPhone 15 Pro',
                'vendor': 'Apple',
                'quantity': 50,
                'original_price': 1199.99,
                'selling_price': 1099.99,
                'discription': 'Latest iPhone with A17 Pro chip, titanium design, and advanced camera system.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Electronics',
                'name': 'Samsung Galaxy S24',
                'vendor': 'Samsung',
                'quantity': 45,
                'original_price': 999.99,
                'selling_price': 899.99,
                'discription': 'Flagship Samsung phone with AI features and stunning display.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Electronics',
                'name': 'MacBook Air M3',
                'vendor': 'Apple',
                'quantity': 30,
                'original_price': 1299.99,
                'selling_price': 1199.99,
                'discription': 'Ultra-thin laptop with M3 chip, perfect for work and creativity.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Electronics',
                'name': 'Sony WH-1000XM5',
                'vendor': 'Sony',
                'quantity': 100,
                'original_price': 399.99,
                'selling_price': 349.99,
                'discription': 'Premium noise-canceling wireless headphones with exceptional sound quality.',
                'status': False,
                'trending': False,
            },
            {
                'category': 'Electronics',
                'name': 'iPad Pro 12.9"',
                'vendor': 'Apple',
                'quantity': 40,
                'original_price': 1099.99,
                'selling_price': 999.99,
                'discription': 'Powerful tablet with M2 chip and stunning Liquid Retina XDR display.',
                'status': False,
                'trending': True,
            },
            
            # Clothing
            {
                'category': 'Clothing',
                'name': "Men's Leather Jacket",
                'vendor': 'Levi\'s',
                'quantity': 75,
                'original_price': 299.99,
                'selling_price': 249.99,
                'discription': 'Classic leather jacket with modern fit. Perfect for any season.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Clothing',
                'name': "Women's Summer Dress",
                'vendor': 'H&M',
                'quantity': 120,
                'original_price': 79.99,
                'selling_price': 59.99,
                'discription': 'Lightweight, floral summer dress. Comfortable and stylish.',
                'status': False,
                'trending': False,
            },
            {
                'category': 'Clothing',
                'name': "Men's Running Shoes",
                'vendor': 'Nike',
                'quantity': 90,
                'original_price': 149.99,
                'selling_price': 129.99,
                'discription': 'High-performance running shoes with superior cushioning and support.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Clothing',
                'name': "Women's Yoga Pants",
                'vendor': 'Lululemon',
                'quantity': 85,
                'original_price': 98.00,
                'selling_price': 88.00,
                'discription': 'Comfortable, stretchy yoga pants perfect for workouts or casual wear.',
                'status': False,
                'trending': False,
            },
            
            # Home & Kitchen
            {
                'category': 'Home & Kitchen',
                'name': 'Keurig Coffee Maker',
                'vendor': 'Keurig',
                'quantity': 60,
                'original_price': 129.99,
                'selling_price': 99.99,
                'discription': 'Single-serve coffee maker. Brews perfect cup in minutes.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Home & Kitchen',
                'name': 'Ninja Air Fryer',
                'vendor': 'Ninja',
                'quantity': 55,
                'original_price': 149.99,
                'selling_price': 119.99,
                'discription': 'Multi-functional air fryer with large capacity. Healthy cooking made easy.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Home & Kitchen',
                'name': 'Dyson Vacuum Cleaner',
                'vendor': 'Dyson',
                'quantity': 35,
                'original_price': 599.99,
                'selling_price': 499.99,
                'discription': 'Powerful cordless vacuum with advanced filtration system.',
                'status': False,
                'trending': False,
            },
            {
                'category': 'Home & Kitchen',
                'name': 'Instant Pot Duo',
                'vendor': 'Instant Pot',
                'quantity': 70,
                'original_price': 99.99,
                'selling_price': 79.99,
                'discription': '7-in-1 programmable pressure cooker. Fast and easy meal preparation.',
                'status': False,
                'trending': True,
            },
            
            # Books
            {
                'category': 'Books',
                'name': 'Atomic Habits',
                'vendor': 'Random House',
                'quantity': 200,
                'original_price': 27.99,
                'selling_price': 19.99,
                'discription': 'Transformative guide on building good habits by James Clear.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Books',
                'name': 'The Psychology of Money',
                'vendor': 'Harriman House',
                'quantity': 150,
                'original_price': 24.99,
                'selling_price': 17.99,
                'discription': 'Timeless lessons on wealth, greed, and happiness by Morgan Housel.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Books',
                'name': 'Harry Potter Box Set',
                'vendor': 'Scholastic',
                'quantity': 80,
                'original_price': 99.99,
                'selling_price': 79.99,
                'discription': 'Complete collection of Harry Potter series. Perfect gift for fans.',
                'status': False,
                'trending': False,
            },
            
            # Sports & Outdoors
            {
                'category': 'Sports & Outdoors',
                'name': 'Yoga Mat Premium',
                'vendor': 'Manduka',
                'quantity': 110,
                'original_price': 89.99,
                'selling_price': 69.99,
                'discription': 'Eco-friendly, non-slip yoga mat with excellent cushioning.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Sports & Outdoors',
                'name': 'Camping Tent 4-Person',
                'vendor': 'Coleman',
                'quantity': 45,
                'original_price': 199.99,
                'selling_price': 159.99,
                'discription': 'Spacious waterproof tent perfect for family camping trips.',
                'status': False,
                'trending': False,
            },
            {
                'category': 'Sports & Outdoors',
                'name': 'Adjustable Dumbbells Set',
                'vendor': 'Bowflex',
                'quantity': 50,
                'original_price': 349.99,
                'selling_price': 299.99,
                'discription': 'Space-saving adjustable dumbbells, 5-52.5 lbs per dumbbell.',
                'status': False,
                'trending': True,
            },
            
            # Beauty & Personal Care
            {
                'category': 'Beauty & Personal Care',
                'name': 'Revitalizing Face Serum',
                'vendor': 'The Ordinary',
                'quantity': 180,
                'original_price': 29.99,
                'selling_price': 24.99,
                'discription': 'Powerful anti-aging serum with hyaluronic acid and vitamins.',
                'status': False,
                'trending': True,
            },
            {
                'category': 'Beauty & Personal Care',
                'name': 'Electric Toothbrush',
                'vendor': 'Oral-B',
                'quantity': 95,
                'original_price': 79.99,
                'selling_price': 59.99,
                'discription': 'Rechargeable electric toothbrush with pressure sensor and timer.',
                'status': False,
                'trending': False,
            },
            {
                'category': 'Beauty & Personal Care',
                'name': 'Hair Dryer Professional',
                'vendor': 'Dyson',
                'quantity': 40,
                'original_price': 429.99,
                'selling_price': 399.99,
                'discription': 'Fast-drying, intelligent heat control hair dryer for healthy shine.',
                'status': False,
                'trending': True,
            },
        ]

        for prod_data in products_data:
            category = categories[prod_data['category']]
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                Category=category,
                defaults={
                    'vendor': prod_data['vendor'],
                    'quantity': prod_data['quantity'],
                    'original_price': prod_data['original_price'],
                    'selling_price': prod_data['selling_price'],
                    'discription': prod_data['discription'],
                    'status': prod_data['status'],
                    'trending': prod_data['trending'],
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created product: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'  → Product already exists: {product.name}'))

        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('✓ Data population completed successfully!'))
        self.stdout.write(self.style.SUCCESS(f'  • Categories created: {len(categories_data)}'))
        self.stdout.write(self.style.SUCCESS(f'  • Products created: {len(products_data)}'))
        self.stdout.write(self.style.SUCCESS('='*60))
