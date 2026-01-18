======
Oscar
======

A domain-driven e-commerce framework for Django.

Oscar is a powerful e-commerce framework for Django designed for building domain-driven
sites. It is structured such that any part of the core functionality can be
customized to suit the needs of your project. This allows a wide range of
e-commerce requirements to be handled, from large-scale B2C sites to complex B2B
sites rich in domain-specific business logic.

Features
--------

* **Highly Customizable** - Any part of the core functionality can be overridden to suit your needs
* **Domain-Driven Design** - Built with DDD principles for complex business logic
* **Full-Featured Dashboard** - Comprehensive admin interface for managing your store
* **Flexible Product Catalog** - Support for various product types and structures
* **Promotions & Vouchers** - Built-in support for discounts, offers, and voucher codes
* **Multi-Warehouse Support** - Manage inventory across multiple locations
* **Search Integration** - Built-in support for search engines like Elasticsearch
* **Payment Gateway Ready** - Easy integration with various payment providers
* **Internationalization** - Full i18n support for multi-language stores

Tech Stack
----------

* Python 3.8+
* Django 4.2+ / 5.2+
* PostgreSQL (recommended)
* Elasticsearch (optional, for search)

Quick Start
-----------

Install the package::

    pip install oscar

Add to your Django settings::

    from oscar import INSTALLED_APPS as OSCAR_APPS
    INSTALLED_APPS = [...] + OSCAR_APPS

Run migrations::

    python manage.py migrate

Screenshots
-----------

The framework includes a sandbox site that demonstrates all features with a clean,
Bootstrap-based design - perfect as a starting point for building elegant e-commerce sites.

Project Structure
-----------------

::

    oscar/
    +-- apps/
    |   +-- catalogue/      # Product management
    |   +-- basket/         # Shopping cart
    |   +-- checkout/       # Checkout flow
    |   +-- order/          # Order processing
    |   +-- customer/       # Customer accounts
    |   +-- dashboard/      # Admin interface
    |   +-- offer/          # Promotions & discounts
    |   +-- voucher/        # Voucher codes
    |   +-- shipping/       # Shipping methods
    |   +-- payment/        # Payment processing
    +-- templates/          # Default templates
    +-- static/             # Static assets

Author
------

**Daniel Podbrezsky** - `GitHub <https://github.com/wariok-gm/django-oscar-ecom>`_

License
-------

This project is released under the BSD license. See the `LICENSE <LICENSE>`_ file for details.

Contributing
------------

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (``git checkout -b feature/amazing-feature``)
3. Commit your changes (``git commit -m 'Add some amazing feature'``)
4. Push to the branch (``git push origin feature/amazing-feature``)
5. Open a Pull Request
