# from django.shortcuts import get_object_or_404, render,redirect
# from django.core.cache import cache
# from django.views.generic import CreateView
# from django.urls import reverse_lazy
# from .form import ContactMessageForm, TestimonialForm, BookingForm
# from django.contrib import messages
# from .models import (
#     Service, 
#     Specification, 
#     Product, 
#     TeamMember, 
#     Client, 
#     Testimonial,
#     Branch,
#     BlogPost,
#     CompanyOverview,
#     HeroSlide
# )

# # Cache timeout duration (in seconds)
# CACHE_TIMEOUT = 1  # 15 minutes


# def home(request):
#     """
#     Renders the home page with cached data.

#     Fetches and displays:
#     - Active clients
#     - Available services
#     - Active blog posts (ordered by post date)
#     - Active testimonials (ordered by creation date)
#     """
#     cache_key = 'home_page_data'
#     cached_data = cache.get(cache_key)

#     if cached_data is None:
#         hero_slides = HeroSlide.objects.all().order_by('id')
#         services = Service.objects.filter(is_popular=True)
#         products = Product.objects.all()[:4]
#         clients = Client.objects.filter(is_active=True)
#         posts = BlogPost.objects.filter(is_active=True).order_by('-post_date')[:3]
#         testimonials = Testimonial.objects.filter(is_active=True).order_by('-created_at')[:3]

#         cached_data = {
#             'hero_slides':hero_slides,
#             'products': products,
#             'clients': clients,
#             'services': services,
#             'posts': posts,
#             'testimonials': testimonials,
#         }

#         # Cache the data for 15 minutes
#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)
    
#     return render(request, 'index.html', cached_data)


# class TestimonialCreateView(CreateView):
#     """
#     Handles testimonial submission with caching.
#     """
#     model = Testimonial
#     form_class = TestimonialForm
#     success_url = reverse_lazy('home')
    
#     def form_valid(self, form):
#         form.instance.is_active = False  # Keep testimonials inactive until approved
#         return super().form_valid(form)


# def about(request):
#     """
#     Renders the about page with cached data.
#     """
#     cache_key = 'about_page_data'
#     cached_data = cache.get(cache_key)

#     if cached_data is None:
#         specifications = Specification.objects.all()
#         team_members = TeamMember.objects.all().order_by('order')
#         company_overview = CompanyOverview.objects.first()

#         cached_data = {
#             'team_members': team_members,
#             'specifications': specifications,
#             'company_overview': company_overview
#         }

#         # Cache the data for 15 minutes
#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)
    
#     return render(request, 'about.html', cached_data)


# def packages(request):
#     """
#     Renders the packages page with only 'PURIFIER' products.
#     """
#     products = Product.objects.filter(category='PURIFIER')[:3]
#     return render(request, 'packages.html', {'products': products})



# def products(request):
#     """
#     Renders the products page with cached data.
#     """
#     cache_key = 'products_page_data'
#     cached_data = cache.get(cache_key)
#     print('Data from cache')

#     if cached_data is None:
#         products = Product.objects.all()
#         categories = Product.CATEGORY_CHOICES

#         cached_data = {
#             'products': products,
#             'categories': categories
#         }

#         # Cache the data for 15 minutes
#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)
    
#     return render(request, 'products.html', cached_data)


# def products_details(request, pk):
#     product = get_object_or_404(Product, pk=pk)
    
#     if request.method == 'POST':
#         form = BookingForm(request.POST)
#         if form.is_valid():
#             booking = form.save(commit=False)
#             booking.product = product
#             booking.save()
#             messages.success(request, 'Booking successful! We will contact you shortly.')
#             return redirect('products_details', pk=pk)
#     else:
#         form = BookingForm()

#     context = {
#         'product': product,
#         'form': form,
#     }
#     return render(request, 'product_details.html', context)


# def services(request):
#     """
#     Renders the services page with cached data.
#     """
#     cache_key = 'services_page_data'
#     cached_data = cache.get(cache_key)

#     if cached_data is None:
#         services = Service.objects.all()
#         specifications = Specification.objects.all()

#         cached_data = {
#             'services': services,
#             'specifications': specifications
#         }

#         # Cache the data for 15 minutes
#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)
    
#     return render(request, 'services.html', cached_data)


# def blog(request):
#     """
#     Renders the blog page with cached data.
#     """
#     cache_key = 'blog_page_data'
#     cached_data = cache.get(cache_key)

#     if cached_data is None:
#         posts = BlogPost.objects.all().order_by('-post_date').filter(is_active=True)

#         cached_data = {'posts': posts}

#         # Cache the data for 15 minutes
#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)
    
#     return render(request, 'blog.html', cached_data)



# def contact(request):
#     """
#     Renders the contact page and handles form submissions with cached data.
#     """
#     cache_key = 'contact_page_data'
#     cached_data = cache.get(cache_key)

#     if cached_data is None:
#         success = False
#         if request.method == 'POST':
#             form = ContactMessageForm(request.POST)
#             if form.is_valid():
#                 form.save()
#                 success = True

#         else:
#             form = ContactMessageForm()

#         # Convert QuerySet to a list of dictionaries (serializable)
#         branches = list(Branch.objects.filter(is_active=True).values('name', 'address', 'phone'))

#         cached_data = {
#             'success': success,
#             'branches': branches  # Store serializable data instead of QuerySet
#         }

#         cache.set(cache_key, cached_data, timeout=CACHE_TIMEOUT)

#     else:
#         branches = cached_data.get('branches', [])

#     return render(request, 'contact.html', {
#         'form': ContactMessageForm(),  # Avoid storing form in cache
#         'success': cached_data.get('success', False),
#         'branches': branches
#     })
from django.shortcuts import render

# ✅ No model imports, no cache, no forms, no DB queries
# ✅ All data replaced with static context
# ✅ Ideal for static site generation

def home(request):
    """
    Static-safe version of the home page.
    Uses hardcoded data instead of database queries.
    """
    hero_slides = [
        {'title': 'Welcome to AquaHealthy', 'image': '/static/images/hero1.jpg'},
        {'title': 'Pure Water, Healthy Life', 'image': '/static/images/hero2.jpg'},
    ]
    services = [
        {'name': 'Water Purification', 'description': 'Advanced multi-stage filtration.'},
        {'name': 'Installation & Maintenance', 'description': 'Professional service support.'},
    ]
    products = [
        {'name': 'Kangen Machine', 'image': '/static/images/product1.jpg'},
        {'name': 'Purifier Max', 'image': '/static/images/product2.jpg'},
    ]
    clients = [
        {'name': 'ABC Hospital', 'logo': '/static/images/client1.png'},
        {'name': 'Healthy Homes', 'logo': '/static/images/client2.png'},
    ]
    posts = [
        {'title': 'Importance of Clean Water', 'date': '2025-10-01'},
        {'title': '5 Reasons to Drink Alkaline Water', 'date': '2025-09-10'},
    ]
    testimonials = [
        {'name': 'John Doe', 'feedback': 'Fantastic service! Water tastes great.', 'image': '/static/images/testimonial1.jpg'},
        {'name': 'Jane Smith', 'feedback': 'Quick installation and great quality.', 'image': '/static/images/testimonial2.jpg'},
    ]
    context = {
        'hero_slides': hero_slides,
        'products': products,
        'clients': clients,
        'services': services,
        'posts': posts,
        'testimonials': testimonials,
    }
    return render(request, 'index.html', context)


def about(request):
    """
    Static-safe version of the about page.
    """
    team_members = [
        {'name': 'Rajesh Kumar', 'position': 'Founder', 'image': '/static/images/team1.jpg'},
        {'name': 'Anita Sharma', 'position': 'Operations Head', 'image': '/static/images/team2.jpg'},
    ]
    specifications = [
        {'key': 'Years of Experience', 'value': '10+'},
        {'key': 'Happy Customers', 'value': '5000+'},
    ]
    company_overview = {
        'mission': 'Providing pure, healthy water solutions for every home.',
        'vision': 'To be India’s most trusted name in water purification.',
    }
    context = {
        'team_members': team_members,
        'specifications': specifications,
        'company_overview': company_overview,
    }
    return render(request, 'about.html', context)


def packages(request):
    """
    Static-safe version of the packages page.
    """
    products = [
        {'name': 'Starter Purifier', 'price': '₹9,999'},
        {'name': 'Premium Kangen Set', 'price': '₹29,999'},
        {'name': 'Ultra Health Kit', 'price': '₹49,999'},
    ]
    return render(request, 'packages.html', {'products': products})


def products(request):
    """
    Static-safe version of products listing page.
    """
    products = [
        {'id': 1, 'name': 'Kangen Machine', 'category': 'PURIFIER', 'image': '/static/images/product1.jpg'},
        {'id': 2, 'name': 'RO Purifier', 'category': 'PURIFIER', 'image': '/static/images/product2.jpg'},
        {'id': 3, 'name': 'RO Purifier', 'category': 'PURIFIER', 'image': '/static/images/product2.jpg'},
    ]
    categories = ['PURIFIER', 'FILTER', 'ACCESSORIES']
    return render(request, 'products.html', {'products': products, 'categories': categories})


def products_details(request, pk):
    products = {
        1: {'name': 'Leveluk K8', 'desc': '8 platinum plates', 'image': '/static/images/leveluk-k8.jpg'},
        2: {'name': 'Anespa DX', 'desc': 'Mineral ion water system', 'image': '/static/images/anespa-dx.jpg'},
        3: {'name': 'Super501', 'desc': 'High capacity filtration', 'image': '/static/images/super501.jpg'},
    }
    product = products.get(pk)
    return render(request, 'product_details.html', {'product': product})


def services(request):
    """
    Static-safe version of services page.
    """
    services = [
        {'name': 'Water Analysis', 'description': 'We analyze and recommend solutions.'},
        {'name': 'Installation', 'description': 'Quick and professional installation.'},
    ]
    specifications = [
        {'key': 'Service Reach', 'value': 'Pan India'},
        {'key': 'Support', 'value': '24/7 assistance'},
    ]
    return render(request, 'services.html', {'services': services, 'specifications': specifications})


def blog(request):
    """
    Static-safe version of blog page.
    """
    posts = [
        {'title': 'How Water Quality Impacts Health', 'date': '2025-09-20'},
        {'title': 'Why Choose Alkaline Water?', 'date': '2025-08-10'},
    ]
    return render(request, 'blog.html', {'posts': posts})


def contact(request):
    """
    Static-safe version of contact page.
    """
    branches = [
        {'name': 'Chennai HQ', 'address': 'Valaiyapathi Salai, Mogappair East, Chennai, 600037', 'phone': '+91 98765 43210'},
        {'name': 'Coimbatore Branch', 'address': 'Race Course, Coimbatore', 'phone': '+91 91234 56789'},
    ]
    return render(request, 'contact.html', {'branches': branches, 'success': False})
