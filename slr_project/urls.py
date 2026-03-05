"""
slr_project/urls.py
===================
Project-level URL configuration.

All URLs are delegated to the 'predictor' application.
Django's built-in admin interface is also available at /admin/.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin (always keep this available)
    path("admin/", admin.site.urls),

    # Delegate every other URL to the predictor app
    path("", include("predictor.urls")),
]
