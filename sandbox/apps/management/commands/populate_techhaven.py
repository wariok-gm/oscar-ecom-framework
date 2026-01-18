"""
Django management command to populate the Oscar database with a realistic
tech/electronics store catalogue. Creates TechHaven store with products
across multiple categories: Laptops, Smartphones, Audio, Accessories, Gaming.

Usage:
    python manage.py populate_techhaven
"""

from decimal import Decimal
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from oscar.apps.catalogue.models import (
    Product, ProductClass, Category, ProductAttribute, ProductAttributeValue
)
from oscar.apps.partner.models import Partner, StockRecord


class Command(BaseCommand):
    help = 'Populate the database with TechHaven store products and categories'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            dest='clear',
            default=False,
            help='Clear existing products and categories before populating',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        """Execute the command to populate TechHaven database."""

        if options['clear']:
            self.stdout.write('Clearing existing data...')
            self.clear_existing_data()

        self.stdout.write('Creating TechHaven store...')

        try:
            # Create partner (vendor/supplier)
            partner = self.create_partner()

            # Create product classes
            product_classes = self.create_product_classes()

            # Create categories
            categories = self.create_categories()

            # Create products
            products_created = self.create_products(partner, product_classes, categories)

            self.stdout.write(
                self.style.SUCCESS(
                    f'\nSuccessfully created TechHaven store with {products_created} products!'
                )
            )

        except Exception as e:
            raise CommandError(f'Error populating database: {str(e)}')

    def clear_existing_data(self):
        """Clear existing products and categories."""
        Product.objects.all().delete()
        Category.objects.all().delete()
        ProductClass.objects.all().delete()
        Partner.objects.exclude(name='Default Partner').delete()

    def create_partner(self):
        """Create or get the TechHaven partner (supplier/vendor)."""
        partner, created = Partner.objects.get_or_create(
            name='TechHaven Inc.',
            defaults={
                'code': 'techhaven',
            }
        )
        if created:
            self.stdout.write(f'  Created partner: {partner.name}')
        else:
            self.stdout.write(f'  Using existing partner: {partner.name}')
        return partner

    def create_product_classes(self):
        """Create product classes for different product types."""
        product_classes = {}

        classes_data = {
            'laptop': {
                'name': 'Laptop',
                'requires_shipping': True,
                'track_stock': True,
            },
            'smartphone': {
                'name': 'Smartphone',
                'requires_shipping': True,
                'track_stock': True,
            },
            'audio': {
                'name': 'Audio Equipment',
                'requires_shipping': True,
                'track_stock': True,
            },
            'accessory': {
                'name': 'Accessory',
                'requires_shipping': True,
                'track_stock': True,
            },
            'gaming': {
                'name': 'Gaming Device',
                'requires_shipping': True,
                'track_stock': True,
            },
        }

        for class_code, class_data in classes_data.items():
            product_class, created = ProductClass.objects.get_or_create(
                name=class_data['name'],
                defaults={
                    'requires_shipping': class_data['requires_shipping'],
                    'track_stock': class_data['track_stock'],
                }
            )
            product_classes[class_code] = product_class
            if created:
                self.stdout.write(f'  Created product class: {product_class.name}')

        return product_classes

    def create_categories(self):
        """Create product categories."""
        categories = {}

        categories_data = {
            'laptops': {
                'name': 'Laptops',
                'description': 'Portable computers for work, study, and entertainment',
            },
            'smartphones': {
                'name': 'Smartphones',
                'description': 'Latest smartphone devices with cutting-edge technology',
            },
            'audio': {
                'name': 'Audio',
                'description': 'Premium audio devices including headphones, speakers, and earbuds',
            },
            'accessories': {
                'name': 'Accessories',
                'description': 'Essential tech accessories to enhance your devices',
            },
            'gaming': {
                'name': 'Gaming',
                'description': 'Gaming peripherals and devices for serious gamers',
            },
        }

        for cat_code, cat_data in categories_data.items():
            # Category model uses treebeard, need to check if it exists
            try:
                category = Category.objects.get(name=cat_data['name'])
            except Category.DoesNotExist:
                # Create as root node if it doesn't exist
                category = Category.add_root(
                    name=cat_data['name'],
                    description=cat_data['description']
                )
                self.stdout.write(f'  Created category: {category.name}')

            categories[cat_code] = category

        return categories

    def create_products(self, partner, product_classes, categories):
        """Create all products for TechHaven store."""
        products_data = [
            # LAPTOPS
            {
                'title': 'ProBook 15 Laptop',
                'category': 'laptops',
                'product_class': 'laptop',
                'description': 'High-performance 15-inch laptop with Intel Core i7, 16GB RAM, '
                              '512GB SSD. Perfect for professionals and content creators.',
                'price': Decimal('1299.99'),
                'stock': 45,
            },
            {
                'title': 'UltraSlim Air 13 Laptop',
                'category': 'laptops',
                'product_class': 'laptop',
                'description': 'Ultra-thin and lightweight 13-inch laptop weighing just 2.5 lbs. '
                              'Intel Core i5, 8GB RAM, 256GB SSD. Ideal for travelers.',
                'price': Decimal('899.99'),
                'stock': 62,
            },
            {
                'title': 'WorkStation Pro 17 Laptop',
                'category': 'laptops',
                'product_class': 'laptop',
                'description': 'Professional 17-inch workstation with Intel Xeon, 32GB RAM, '
                              '1TB SSD, NVIDIA RTX 4070. For demanding creative work.',
                'price': Decimal('2499.99'),
                'stock': 18,
            },
            {
                'title': 'BudgetBook 14 Laptop',
                'category': 'laptops',
                'product_class': 'laptop',
                'description': 'Affordable 14-inch laptop with AMD Ryzen 5, 8GB RAM, 256GB SSD. '
                              'Great for students and casual users.',
                'price': Decimal('499.99'),
                'stock': 95,
            },
            {
                'title': 'GameLap Elite 15 Laptop',
                'category': 'laptops',
                'product_class': 'laptop',
                'description': 'Gaming laptop with Intel Core i9, 16GB RAM, NVIDIA RTX 4060, '
                              '1TB SSD. 144Hz display for smooth gaming.',
                'price': Decimal('1799.99'),
                'stock': 28,
            },

            # SMARTPHONES
            {
                'title': 'SmartPhone X Pro 256GB',
                'category': 'smartphones',
                'product_class': 'smartphone',
                'description': 'Flagship smartphone with 6.7-inch OLED display, A17 Pro chip, '
                              '256GB storage, advanced triple camera system, 5G.',
                'price': Decimal('1099.99'),
                'stock': 78,
            },
            {
                'title': 'SmartPhone X 128GB',
                'category': 'smartphones',
                'product_class': 'smartphone',
                'description': 'Premium smartphone with 6.1-inch OLED display, A17 Pro chip, '
                              '128GB storage, dual camera system, 5G support.',
                'price': Decimal('799.99'),
                'stock': 112,
            },
            {
                'title': 'MegaPhone Ultra 512GB',
                'category': 'smartphones',
                'product_class': 'smartphone',
                'description': 'Ultra-premium 6.8-inch display, Snapdragon 8 Gen 3, 512GB storage, '
                              'quad camera, 240W charging, aerospace-grade titanium frame.',
                'price': Decimal('1499.99'),
                'stock': 32,
            },
            {
                'title': 'EconomyPhone 4G 64GB',
                'category': 'smartphones',
                'product_class': 'smartphone',
                'description': 'Budget-friendly smartphone with 6.5-inch IPS display, Snapdragon 680, '
                              '64GB storage, dual camera, excellent battery life.',
                'price': Decimal('299.99'),
                'stock': 156,
            },
            {
                'title': 'MidRange Phone 5G 256GB',
                'category': 'smartphones',
                'product_class': 'smartphone',
                'description': 'Balanced mid-range phone with 6.6-inch AMOLED display, MediaTek Dimensity, '
                              '256GB storage, 5G connectivity, 120Hz refresh rate.',
                'price': Decimal('599.99'),
                'stock': 89,
            },

            # AUDIO
            {
                'title': 'SoundMax Wireless Earbuds Pro',
                'category': 'audio',
                'product_class': 'audio',
                'description': 'Premium noise-canceling wireless earbuds with 40-hour battery, '
                              'Bluetooth 5.3, hi-res audio, premium active noise cancellation.',
                'price': Decimal('349.99'),
                'stock': 73,
            },
            {
                'title': 'BassBoom Over-Ear Headphones',
                'category': 'audio',
                'product_class': 'audio',
                'description': '30-hour battery, powerful bass, Bluetooth 5.0, foldable design, '
                              'comfortable for all-day wear, premium sound quality.',
                'price': Decimal('249.99'),
                'stock': 54,
            },
            {
                'title': 'StudioAudio Monitor Speakers',
                'category': 'audio',
                'product_class': 'audio',
                'description': 'Professional studio reference monitors with Bluetooth and USB connectivity, '
                              'powered, 50W output, flat frequency response.',
                'price': Decimal('599.99'),
                'stock': 23,
            },
            {
                'title': 'PortableBeat Speaker',
                'category': 'audio',
                'product_class': 'audio',
                'description': 'Compact waterproof Bluetooth speaker with 12-hour battery, '
                              '360-degree sound, IPX7 rating, premium build quality.',
                'price': Decimal('129.99'),
                'stock': 141,
            },
            {
                'title': 'CristaSound Earbuds Standard',
                'category': 'audio',
                'product_class': 'audio',
                'description': 'Affordable wireless earbuds with 6-hour battery, Bluetooth 5.0, '
                              'lightweight design, noise reduction, charging case.',
                'price': Decimal('79.99'),
                'stock': 203,
            },

            # ACCESSORIES
            {
                'title': 'UltraFast USB-C Hub',
                'category': 'accessories',
                'product_class': 'accessory',
                'description': 'Multi-port USB-C hub with Ethernet, HDMI, USB 3.0, SD card reader, '
                              'and power delivery. Perfect for laptops.',
                'price': Decimal('79.99'),
                'stock': 168,
            },
            {
                'title': 'ProShield Laptop Case 15"',
                'category': 'accessories',
                'product_class': 'accessory',
                'description': 'Durable neoprene laptop case for 15-inch laptops with extra padding, '
                              'water-resistant material, comfortable carrying handles.',
                'price': Decimal('39.99'),
                'stock': 234,
            },
            {
                'title': 'PowerBank Ultra 65000mAh',
                'category': 'accessories',
                'product_class': 'accessory',
                'description': '65000mAh high-capacity power bank with 65W USB-C power delivery, '
                              'fast charging, dual USB-A ports, LED display.',
                'price': Decimal('149.99'),
                'stock': 87,
            },
            {
                'title': 'TechShield Screen Protector Pack',
                'category': 'accessories',
                'product_class': 'accessory',
                'description': 'Pack of 3 tempered glass screen protectors with easy installation kit, '
                              'bubble-free application, anti-glare coating.',
                'price': Decimal('19.99'),
                'stock': 412,
            },
            {
                'title': 'Premium Charging Cable Set',
                'category': 'accessories',
                'product_class': 'accessory',
                'description': 'Set of 3 premium braided USB-C cables (2m, 1m, 0.5m) with fast charging, '
                              'durable construction, lifetime warranty.',
                'price': Decimal('34.99'),
                'stock': 256,
            },

            # GAMING
            {
                'title': 'ProGamer Mechanical Keyboard RGB',
                'category': 'gaming',
                'product_class': 'gaming',
                'description': 'Mechanical gaming keyboard with RGB backlighting, customizable switches, '
                              'programmable macros, premium aluminum frame, USB and wireless.',
                'price': Decimal('199.99'),
                'stock': 94,
            },
            {
                'title': 'UltraPrecision Gaming Mouse',
                'category': 'gaming',
                'product_class': 'gaming',
                'description': '16000 DPI optical sensor, 8 programmable buttons, ultra-fast 1ms polling, '
                              'ergonomic design, wireless with 60-hour battery.',
                'price': Decimal('89.99'),
                'stock': 127,
            },
            {
                'title': 'GamePad Elite Wireless Controller',
                'category': 'gaming',
                'product_class': 'gaming',
                'description': 'Premium wireless gaming controller compatible with PC and console, '
                              '30-hour battery, haptic feedback, programmable buttons.',
                'price': Decimal('149.99'),
                'stock': 76,
            },
            {
                'title': 'VisionRGX 27" Gaming Monitor',
                'category': 'gaming',
                'product_class': 'gaming',
                'description': '27-inch 1440p gaming monitor with 165Hz refresh rate, 1ms response time, '
                              'G-Sync compatible, HDR support, premium IPS panel.',
                'price': Decimal('449.99'),
                'stock': 35,
            },
            {
                'title': 'GamingDesk Pro RGB',
                'category': 'gaming',
                'product_class': 'gaming',
                'description': 'Large gaming desk with built-in RGB lighting, cable management, '
                              'mouse pad surface, adjustable height, supports 2 monitors.',
                'price': Decimal('399.99'),
                'stock': 18,
            },
        ]

        products_created = 0

        self.stdout.write('\nCreating products:')
        for product_data in products_data:
            try:
                # Create the product
                product = Product.objects.create(
                    title=product_data['title'],
                    product_class=product_classes[product_data['product_class']],
                    structure='standalone',
                    description=product_data['description'],
                )

                # Add to category
                category = categories[product_data['category']]
                product.categories.add(category)

                # Create stock record (inventory)
                StockRecord.objects.create(
                    product=product,
                    partner=partner,
                    partner_sku=product_data['title'].lower().replace(' ', '-'),
                    price=product_data['price'],
                    num_in_stock=product_data['stock'],
                    num_allocated=0,
                )

                products_created += 1
                self.stdout.write(
                    f'  ✓ {product.title} (${product_data["price"]}) - '
                    f'Stock: {product_data["stock"]}'
                )

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(
                        f'  ✗ Error creating {product_data["title"]}: {str(e)}'
                    )
                )

        return products_created
