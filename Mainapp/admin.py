# from django.contrib import admin
# from django.http import HttpResponse
# from reportlab.pdfgen import canvas
# from .models import (
#     ContactMessage,
#     Service,
#     Specification,
#     Product,
#     TeamMember,
#     Client,
#     Testimonial,
#     Branch, 
#     BlogPost,
#     CompanyOverview,
#     ProductBooking,
#     HeroSlide
# ) 

# """
# This module registers models with the Django admin interface and customizes their display settings.
# """

# # Register your models here.

# @admin.register(HeroSlide)
# class HeroSlideAdmin(admin.ModelAdmin):
#     list_display = ('id','title', 'preview_image', 'button_text', 'button_link')
#     search_fields = ('title', 'description', 'button_text')
#     list_editable = ('button_text', 'button_link')
#     ordering = ('id',)

#     def preview_image(self, obj):
#         if obj.image:
#             return f"<img src='{obj.image.url}' style='height:60px; border-radius:4px;'/>"
#         return "No image"
#     preview_image.allow_tags = True
#     preview_image.short_description = "Image Preview"
    

# class Admin_Testimonial(admin.ModelAdmin):
#     """
#     Admin configuration for managing testimonials.
#     Displays ID, name, position, rating, and creation date.
#     Allows filtering by rating and creation date.
#     Enables search by name and position.
#     """
#     list_display = ('id', 'name', 'position', 'rating', 'created_at')
#     list_filter = ('rating', 'created_at')
#     search_fields = ('name', 'position')



# class Admin_Client(admin.ModelAdmin):
#     """
#     Admin configuration for managing clients.
#     Displays ID, name, logo, website, activation status, and creation date.
#     Allows filtering by activation status and creation date.
#     Enables search by name and website.
#     """
#     list_display = ('id', 'name', 'logo', 'website', 'is_active', 'created_at')
#     list_filter = ('is_active', 'created_at')
#     search_fields = ('name', 'website')



# class Admin_Overview(admin.ModelAdmin):
#     """
#     Admin configuration for managing company overview.
#     Displays ID, title, description, highlights, experience, installed systems, satisfaction, mission, vision, and goals.
#     Allows filtering and searching by title.
#     """
#     list_display = ('id', 'title', 'description', 'highlight', 'years_experience', 'systems_installed', 'customer_satisfaction', 'mission', 'vision', 'goal')
#     list_filter = ('id', 'title')
#     search_fields = ('id', 'title')    



# class Admin_TeamMember(admin.ModelAdmin):
#     """
#     Admin configuration for managing team members.
#     Displays ID, name, position, and order.
#     Allows filtering by position and order.
#     Enables search by name and position.
#     """
#     list_display = ('id', 'name', 'position', 'order')
#     list_filter = ('position', 'order')
#     search_fields = ('name', 'position')



# class AdminProduct(admin.ModelAdmin):
#     """
#     Admin configuration for managing products.
#     Displays ID, name, category, and creation date.
#     Allows filtering by category and creation date.
#     Enables search by name and category.
#     """
#     list_display = ('id', 'name', 'category','features','is_active', 'created_at')
#     list_filter = ('category', 'created_at')
#     search_fields = ('name', 'category')



# class AdminService(admin.ModelAdmin):
#     """
#     Admin configuration for managing services.
#     Displays ID, title, and icon.
#     Allows filtering by title and icon.
#     Enables search by title and icon.
#     """
#     list_display = ('id', 'title','description','features','is_popular','icon','order')
#     list_filter = ('title', 'icon')
#     search_fields = ('title', 'icon')



# class AdminSpecification(admin.ModelAdmin):
#     """
#     Admin configuration for managing specifications.
#     Displays ID, title, and icon.
#     Allows filtering by title and icon.
#     Enables search by title and icon.
#     """
#     list_display = ('id', 'title', 'icon')
#     list_filter = ('title', 'icon')
#     search_fields = ('title', 'icon')





# class AdminBlogPost(admin.ModelAdmin):
#     """
#     Admin configuration for managing blog posts.
#     Displays ID, title, content, category, author name, post date, read time, and activation status.
#     Allows filtering by author name, category, and post date.
#     Enables search by title and content.
#     """
#     list_display = ('id', 'title', 'content', 'category', 'author_name', 'post_date', 'read_time', 'is_active')
#     list_filter = ('author_name', 'category', 'post_date')
#     search_fields = ('title', 'content')




# class AdminContactMessage(admin.ModelAdmin):
#     """
#     Admin configuration for managing contact messages.
#     Displays ID, name, email, subject, phone number, and creation date.
#     Allows filtering by creation date.
#     Enables search by name, email, subject, and phone number.
#     Adds an action to download selected contact details as a PDF.
#     """
#     list_display = ('id', 'name', 'email', 'subject', 'number', 'created_at')
#     list_filter = ('created_at',)
#     search_fields = ('name', 'email', 'subject', 'number')
#     actions = ['download_selected_as_pdf']

#     def download_selected_as_pdf(self, request, queryset):
#         # Create a HttpResponse with PDF content type
#         response = HttpResponse(content_type='application/pdf')
#         response['Content-Disposition'] = 'attachment; filename="contact_messages.pdf"'

#         # Create the PDF object using the response as its "file."
#         p = canvas.Canvas(response)
#         y = 800  # starting vertical position
        
#         # Title
#         p.setFont("Helvetica-Bold", 14)
#         p.drawString(30, y, "Contact Messages")
#         y -= 40  # spacing after title
#         p.setFont("Helvetica", 12)

#         # Iterate over the selected records and add them to the PDF
#         # Function to check for page break
#         def check_page_break(current_y, needed_space=20):
#             if current_y < 50:
#                 p.showPage()
#                 p.setFont("Helvetica", 12)
#                 return 800
#             return current_y

#         # Iterate over each selected message
#         for message in queryset:
#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"ID: {message.id}")
#             y -= 20

#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"Name: {message.name}")
#             y -= 20

#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"Email: {message.email}")
#             y -= 20

#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"Subject: {message.subject}")
#             y -= 20

#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"Number: {message.number}")
#             y -= 20

#             y = check_page_break(y, 20)
#             p.drawString(30, y, f"Created At: {message.created_at}")
#             y -= 30  # extra spacing between records

#         p.save()
#         return response

#     download_selected_as_pdf.short_description = "Download selected contact details as PDF"




# class Admin_Branch(admin.ModelAdmin):
#     """
#     Admin configuration for managing company branches.
#     Displays ID, name, address, phone, order, opening hours, and creation date.
#     Allows filtering by creation date.
#     Enables search by name, address, and phone.
#     """
#     list_display = ('id', 'name', 'address', 'phone', 'order', 'opening_hours', 'created_at','is_active')
#     list_filter = ('created_at',)
#     search_fields = ('name', 'address', 'phone')





# class AdminProductBooking(admin.ModelAdmin):
#     list_display = ('id', 'product', 'company_name', 'email', 'mobile', 'quantity', 'company_address', 'created_at')
#     list_filter = ('company_address', 'product', 'created_at')
#     search_fields = ('product', 'company_address', 'company_name', 'email', 'mobile')
#     actions = ['download_selected_as_pdf']

#     def download_selected_as_pdf(self, request, queryset):
#         # Create a HttpResponse object with PDF headers.
#         response = HttpResponse(content_type='application/pdf')
#         response['Content-Disposition'] = 'attachment; filename="product_bookings.pdf"'
        
#         # Create the PDF object using ReportLab's canvas.
#         p = canvas.Canvas(response)
#         y = 800  # Starting vertical position

#         # Add a title
#         p.setFont("Helvetica-Bold", 14)
#         p.drawString(30, y, "Product Bookings")
#         y -= 40
#         p.setFont("Helvetica", 12)

#         # Helper function to check if a page break is needed.
#         def check_page_break(current_y, needed_space=20):
#             if current_y < 50:
#                 p.showPage()
#                 p.setFont("Helvetica", 12)
#                 return 800
#             return current_y

#         # Iterate over each selected booking and print its details line by line.
#         for booking in queryset:
#             y = check_page_break(y)
#             p.drawString(30, y, f"ID: {booking.id}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Product: {booking.product}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Company Name: {booking.company_name}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Email: {booking.email}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Mobile: {booking.mobile}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Quantity: {booking.quantity}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Company Address: {booking.company_address}")
#             y -= 20

#             y = check_page_break(y)
#             p.drawString(30, y, f"Created At: {booking.created_at}")
#             y -= 30  # Extra space between records

#         p.save()
#         return response

#     download_selected_as_pdf.short_description = "Download selected product bookings as PDF"




# # Register models with admin site
# admin.site.site_header = "Aquahealthy Admin"
# admin.site.site_title = "Admin Portal"
# admin.site.index_title = "Welcome to Your Aquahealthy Admin"
# admin.site.register(Testimonial, Admin_Testimonial)
# admin.site.register(Client, Admin_Client)
# admin.site.register(CompanyOverview, Admin_Overview)
# admin.site.register(TeamMember, Admin_TeamMember)
# admin.site.register(Service, AdminService)
# admin.site.register(Specification, AdminSpecification)
# admin.site.register(Product, AdminProduct)
# admin.site.register(BlogPost, AdminBlogPost)
# admin.site.register(ContactMessage, AdminContactMessage)
# admin.site.register(Branch, Admin_Branch)
# admin.site.register(ProductBooking, AdminProductBooking)
