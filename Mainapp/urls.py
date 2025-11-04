from django.urls import path
from django.shortcuts import render


from . import views

"""
URL configuration for the AquaHealthy Water Treatment website.

Defines URL patterns for:
- Home
- About
- Products (including Quick View)
- Services
- Blog
- Contact
- Testimonial creation

Each URL is mapped to its corresponding view function or class-based view.
"""

urlpatterns = [
    path('', views.home, name='home'),  
    path('testimonial/create/', views.TestimonialCreateView.as_view(), name='testimonial_create'), 
    path('about/', views.about, name='about'),
    path('packages/', views.packages, name='packages'),
    path('products/', views.products, name='products'),
    path('products/<int:pk>/', views.products_details, name='products_details'),    
    path('services/', views.services, name='services'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'), 
]


# def get_none():
#     return None

# # For product details (dynamic pages)
# def get_product_ids():
#     from .models import Product  # Adjust model name if different
#     for product in Product.objects.all():
#         yield {'pk': product.pk}

# def get_all_products():
#     # Hardcode static products for generation
#     return [{'pk': 1}, {'pk': 2}, {'pk': 3}]

# urlpatterns = [
#     distill_path('', views.home, name='home', distill_func=get_none, distill_file='index.html'),

#     distill_path('testimonial/create/', views.TestimonialCreateView.as_view(), name='testimonial_create', distill_func=get_none),
    
#     distill_path('about/', views.about, name='about', distill_func=get_none),
    
#     distill_path('packages/', views.packages, name='packages', distill_func=get_none),
    
#     distill_path('products/', views.products, name='products', distill_func=get_none),
    
#     distill_path(
#         'products/<int:pk>/',
#         views.products_details,
#         name='products_details',
#         distill_func=get_all_products,
#     ),    
#     distill_path('services/', views.services, name='services', distill_func=get_none),
    
#     distill_path('blog/', views.blog, name='blog', distill_func=get_none),
    
#     distill_path('contact/', views.contact, name='contact', distill_func=get_none),
# ]
