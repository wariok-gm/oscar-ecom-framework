# TechHaven Quick Start Guide

Get your portfolio e-commerce catalog running in 60 seconds!

## One-Command Setup

```bash
cd /Users/mac/Development/django-oscar-master/sandbox
source ../venv/bin/activate
python manage.py populate_techhaven
```

That's it! You now have:
- 25 products
- 5 categories
- $785,822.84 in inventory value
- Fully functional e-commerce catalog

## View Your Store

### In Django Admin
```bash
python manage.py runserver
# Visit: http://localhost:8000/admin/
```

**Navigation:**
- Products: `/admin/catalogue/product/`
- Categories: `/admin/catalogue/category/`
- Supplier (Partner): `/admin/partner/partner/`
- Inventory: `/admin/partner/stockrecord/`

### In Python Shell
```bash
python manage.py shell
```

```python
from oscar.apps.catalogue.models import Product
products = Product.objects.all()
for p in products[:5]:
    print(f"{p.title}: ${p.stockrecords.first().price}")
```

## What You Get

### Product Categories
1. **Laptops** - 5 models ($499-$2,499)
2. **Smartphones** - 5 models ($299-$1,499)
3. **Audio** - 5 devices ($79-$599)
4. **Accessories** - 5 items ($19-$149)
5. **Gaming** - 5 peripherals ($89-$449)

### Key Features
- Realistic product names and descriptions
- Professional USD pricing
- Realistic inventory levels (18-412 units per product)
- Proper Oscar model structure
- Transaction-safe database operations

## Files Created

```
/sandbox/apps/management/commands/
├── __init__.py
├── populate_techhaven.py              # Main command (18 KB)
└── README_POPULATE_TECHHAVEN.md       # Full documentation

/sandbox/
├── PORTFOLIO_DEMO.md                  # Interview prep guide
├── QUICK_START.md                     # This file
└── settings.py                        # Updated with 'apps'
```

## Reset & Repopulate

Clear everything and start fresh:

```bash
python manage.py populate_techhaven --clear
```

## For Portfolio/Interviews

### Show Code
```bash
cat apps/management/commands/populate_techhaven.py
```

### Show Data
```bash
python manage.py shell
>>> from oscar.apps.catalogue.models import Product
>>> Product.objects.count()  # Shows: 25
>>> [p.title for p in Product.objects.all()[:3]]
```

### Show in Admin
```bash
python manage.py runserver  # http://localhost:8000/admin
```

## Talking Points

- "25 realistic tech products across 5 categories"
- "Demonstrates Oscar model expertise"
- "Proper transaction management with @transaction.atomic"
- "Idempotent design - can run multiple times safely"
- "Well-organized, maintainable code structure"

## Customize It

### Add More Products
Edit `populate_techhaven.py` line ~176-320 to add products to `products_data[]`

### Add New Category
Edit the `categories_data` dict in `create_categories()` method

### Change Store Name
Replace all instances of "TechHaven" with your store name

## Verify Installation

Quick health check:
```bash
python manage.py populate_techhaven --help
```

Should show:
```
usage: manage.py populate_techhaven [-h] [--clear] ...
Populate the database with TechHaven store products and categories
```

## Troubleshooting

### Command not found?
Make sure settings.py has `'apps'` in INSTALLED_APPS

### Permission errors?
Try: `python manage.py migrate` first

### Want more products?
Scale the `products_data` list in the command file

## Next Steps

- [Read Full Documentation](./apps/management/commands/README_POPULATE_TECHHAVEN.md)
- [Portfolio Interview Guide](./PORTFOLIO_DEMO.md)
- Customize products for your use case
- Add to GitHub for employer showcase

## Database Stats

After running the command:
- **Products**: 25
- **Categories**: 5 (hierarchical tree structure)
- **Product Classes**: 5 (Laptop, Smartphone, Audio, Accessory, Gaming)
- **Supplier/Partner**: 1 (TechHaven Inc.)
- **Stock Records**: 25 (inventory tracking)
- **Total Inventory Value**: $785,822.84
- **Average Product Price**: $572.99
- **Execution Time**: ~2-3 seconds

## Command Options

### Default (Create)
```bash
python manage.py populate_techhaven
```
Creates products if they don't exist. Safe to run multiple times.

### Clear & Recreate
```bash
python manage.py populate_techhaven --clear
```
Deletes all products/categories first, then creates fresh ones.

### Verbose Output
```bash
python manage.py populate_techhaven -v 2
```
Shows detailed information about each operation.

---

**Ready to showcase your Oscar expertise? You're all set!** 🚀

See [PORTFOLIO_DEMO.md](./PORTFOLIO_DEMO.md) for interview tips.
