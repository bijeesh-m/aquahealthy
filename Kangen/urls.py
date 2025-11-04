from django.urls import path
from . import views

"""
URL configuration for the application.

This module defines URL patterns that map to the corresponding views.

Patterns:
- 'kangen/': Maps to the `kangen` view, rendering the 'kangen.html' template.

Each URL pattern is assigned a name for easier reference in templates and views.
"""

urlpatterns = [
    path('kangen/', views.kangen, name='kangen'),
]
