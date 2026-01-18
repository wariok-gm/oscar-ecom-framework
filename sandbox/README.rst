============
Sandbox Site
============

This is a demo/sandbox installation of Oscar e-commerce framework with minimal
customization to get a basic site working. It's intended for local development,
testing, and demonstration purposes.

Features
--------

* A profile model with a few fields, designed to test the account section
  which automatically allows the profile fields to be edited.

Getting Started
---------------

1. Install dependencies::

    pip install -e .[test]

2. Run migrations::

    python manage.py migrate

3. Create a superuser::

    python manage.py createsuperuser

4. Run the development server::

    python manage.py runserver
