# from django.shortcuts import render
# from django.core.cache import cache  # Import the cache module
# from .models import Levelukprodect, Certification, ExpertAuthor, LevelukUser

# CACHE_TIMEOUT  = 900

# def kangen(request):
#     """
#     Renders the 'kangen.html' template with data from multiple models.

#     This view fetches all objects from the following models:
#     - Certification: Ordered by 'order' field.
#     - Levelukprodect: Ordered by 'order' field.
#     - ExpertAuthor: Ordered by 'order' field.
#     - LevelukUser: Ordered by 'order' field.

#     The retrieved data is passed to the template as context variables.

#     Args:
#         request (HttpRequest): The HTTP request object.

#     Returns:
#         HttpResponse: Rendered HTML response with the retrieved data.
#     """
#     # Cache the data for 15 minutes (900 seconds)
#     cache_key = 'kangen_view_data'  # Unique key to store the cache
#     context_data = cache.get(cache_key)  # Try to get data from the cache
    
#     if not context_data:
#         # If cache is empty, fetch the data from the database
#         certifications = Certification.objects.all().order_by('order')
#         leveluks = Levelukprodect.objects.all().order_by('order')
#         expertauthors = ExpertAuthor.objects.all().order_by('order')
#         users = LevelukUser.objects.all().order_by('order')
        
#         # Prepare the context data
#         context_data = {
#             'certifications': certifications,
#             'leveluks': leveluks,
#             'expertauthors': expertauthors,
#             'users': users,
#         }
        
#         # Store the data in the cache for 15 minutes
#         cache.set(cache_key, context_data,CACHE_TIMEOUT)

#     # Return the cached (or newly fetched) data to the template
#     return render(request, 'kangen.html', context_data)


from django.shortcuts import render

def kangen(request):
    certifications = [
        {'name': 'ISO 9001', 'logo': '/static/images/iso9001.png'},
    ]
    leveluks = [
        {'name': 'Leveluk K8', 'image': '/static/images/leveluk-k8.jpg', 'features': '8 platinum plates'},
    ]
    expertauthors = [
        {'name': 'Dr. John Doe', 'book': 'Hydration & Health', 'image': '/static/images/doctor.jpg'},
    ]
    users = [
        {'name': 'Sarah', 'location': 'California', 'image': '/static/images/user.jpg'},
    ]

    context = {
        'certifications': certifications,
        'leveluks': leveluks,
        'expertauthors': expertauthors,
        'users': users,
    }

    return render(request, 'kangen.html', context)
