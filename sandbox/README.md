# TechHaven E-Commerce Platform

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white)
![Django Oscar](https://img.shields.io/badge/Django_Oscar-3.2-44B78B?style=for-the-badge)
![Bootstrap](https://img.shields.io/badge/Bootstrap-4.6-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Ready-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

A full-featured, production-ready e-commerce platform built on **Django Oscar** - the domain-driven e-commerce framework for Django. TechHaven demonstrates enterprise-level architecture patterns, customizable product catalogs, and a seamless shopping experience.

---

## Screenshots

> **Coming Soon** - Screenshots showcasing the storefront, product pages, shopping cart, checkout flow, and admin dashboard will be added here.

| Homepage | Product Detail | Shopping Cart |
|----------|----------------|---------------|
| *Screenshot* | *Screenshot* | *Screenshot* |

| Checkout | Admin Dashboard | Mobile View |
|----------|-----------------|-------------|
| *Screenshot* | *Screenshot* | *Screenshot* |

---

## Features

### Customer-Facing
- **Product Catalog** - Browse products with hierarchical categories and filtering
- **Advanced Search** - Full-text search with relevance ranking
- **Shopping Cart** - Persistent cart with real-time updates
- **Secure Checkout** - Multi-step checkout with address management
- **User Accounts** - Registration, login, order history, and wishlists
- **Responsive Design** - Mobile-first approach for all screen sizes

### Admin & Operations
- **Dashboard Analytics** - Sales reports and performance metrics
- **Product Management** - Bulk uploads, variants, and stock control
- **Order Management** - Order processing, fulfillment tracking, and refunds
- **Customer Management** - User accounts, communication history
- **Promotions Engine** - Vouchers, discounts, and conditional offers

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python 3.10+, Django 4.2 |
| **E-Commerce Framework** | Django Oscar 3.2 |
| **Frontend** | Bootstrap 4.6, HTML5, CSS3, JavaScript |
| **Database** | SQLite (dev) / PostgreSQL (production-ready) |
| **Static Files** | WhiteNoise for efficient static file serving |
| **Task Queue** | Celery-ready architecture |
| **Search** | Django Oscar's built-in search / Elasticsearch-ready |

---

## Quick Start

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/techhaven-ecommerce.git
cd techhaven-ecommerce

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Create a superuser for admin access
python manage.py createsuperuser

# Load sample data (optional)
python manage.py oscar_populate_countries
python manage.py loaddata fixtures/sample_products.json

# Collect static files
python manage.py collectstatic --noinput

# Run the development server
python manage.py runserver
```

### Access the Application
- **Storefront**: http://localhost:8000
- **Admin Dashboard**: http://localhost:8000/dashboard
- **Django Admin**: http://localhost:8000/admin

---

## Project Structure

```
techhaven-ecommerce/
├── manage.py                 # Django management script
├── settings.py               # Project configuration
├── urls.py                   # URL routing
├── wsgi.py                   # WSGI application entry point
│
├── static/                   # Static assets (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/                # Custom template overrides
│   └── oscar/                # Oscar template customizations
│       ├── catalogue/
│       ├── checkout/
│       └── dashboard/
│
├── fixtures/                 # Sample data for development
│
└── requirements.txt          # Python dependencies
```

---

## What I Built & Learned

This project showcases my ability to work with enterprise-grade e-commerce solutions. Key accomplishments include:

### Technical Skills Demonstrated
- **Framework Customization** - Extended Django Oscar's core functionality while maintaining upgrade compatibility
- **Domain-Driven Design** - Worked with Oscar's well-architected, domain-driven codebase
- **Template Overriding** - Customized the frontend by strategically overriding Oscar templates
- **Database Design** - Understood and worked with complex e-commerce data models (products, orders, users, offers)
- **Django Best Practices** - Implemented class-based views, middleware, and Django's ORM effectively

### E-Commerce Domain Knowledge
- Shopping cart and session management
- Multi-step checkout flows
- Payment gateway integration patterns
- Inventory and stock management
- Promotional offers and voucher systems
- Order lifecycle and fulfillment workflows

### Development Practices
- Version control with Git
- Environment-based configuration
- Static file optimization with WhiteNoise
- Database migrations and data fixtures
- Writing maintainable, documented code

---

## Future Enhancements

- [ ] **Payment Integration** - Stripe/PayPal payment gateway implementation
- [ ] **Elasticsearch** - Enhanced search with faceted navigation and autocomplete
- [ ] **REST API** - Django REST Framework API for mobile app integration
- [ ] **Docker** - Containerized deployment configuration
- [ ] **CI/CD Pipeline** - GitHub Actions for automated testing and deployment
- [ ] **Email Notifications** - Transactional emails for orders, shipping updates
- [ ] **Product Reviews** - Customer review and rating system
- [ ] **Recommendation Engine** - "Customers also bought" product suggestions
- [ ] **Multi-currency Support** - International pricing and currency conversion
- [ ] **PWA Features** - Progressive Web App capabilities for mobile users

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

- [Django Oscar](https://github.com/django-oscar/django-oscar) - The incredible e-commerce framework that powers this project
- [Django](https://www.djangoproject.com/) - The web framework for perfectionists with deadlines
- [Bootstrap](https://getbootstrap.com/) - Frontend component library

---

<p align="center">
  <strong>Built with passion for great e-commerce experiences</strong>
  <br><br>
  <a href="https://linkedin.com/in/yourprofile">LinkedIn</a> |
  <a href="https://github.com/yourusername">GitHub</a> |
  <a href="mailto:your.email@example.com">Email</a>
</p>
