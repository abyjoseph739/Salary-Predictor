"""
predictor/urls.py
=================
URL configuration for the 'predictor' Django application.

Routes
------
  /   (empty string)  →  views.index  →  name='index'

This file is included by the project-level  slr_project/urls.py
using path('', include('predictor.urls')).
"""

from django.urls import path
from . import views

app_name = "predictor"   # namespace (optional but good practice)

urlpatterns = [
    # Main page: renders the form and handles prediction result
    path("", views.index, name="index"),
]
