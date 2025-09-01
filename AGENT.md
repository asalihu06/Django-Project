# Simple Blog Django Project

## Commands
- **Run development server**: `python manage.py runserver`
- **Run all tests**: `python manage.py test`
- **Run single test**: `python manage.py test blog.tests.TestClassName.test_method_name`
- **Create migrations**: `python manage.py makemigrations`
- **Apply migrations**: `python manage.py migrate`
- **Create superuser**: `python manage.py createsuperuser`

## Architecture
- **Django 5.0.6** blog application with custom user authentication
- **Database**: SQLite3 (db.sqlite3)
- **Main app**: `blog/` - handles posts, categories, and user management
- **Models**: CustomUser (email-based auth), Post, Category with image uploads
- **Static files**: Served via Django's static files system
- **Templates**: Located in `blog/templates/`

## Code Style
- **Python**: Follow Django conventions, use snake_case for variables/functions
- **Models**: Use `settings.AUTH_USER_MODEL` for user references, SET_NULL for foreign keys
- **Templates**: Use `{% load static %}` for static files, consistent base.html structure
- **Imports**: Django imports first, then third-party, then local imports
- **Authentication**: Email-based login with CustomUser model extending AbstractBaseUser
