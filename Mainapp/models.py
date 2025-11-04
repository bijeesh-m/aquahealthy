# from django.db import models
# from decimal import Decimal

# """
# This module defines the database models for the AquaHealthy Water Treatment website.
# It includes models for testimonials, clients, company overview, team members, products,
# services, specifications, blog posts, contact messages, and branches.
# """

# class HeroSlide(models.Model):
#     title = models.CharField(max_length=255, blank=True, null=True)
#     description = models.TextField(blank=True, null=True)
#     image = models.ImageField(upload_to='hero/')
#     button_text = models.CharField(max_length=50, blank=True)
#     button_link = models.URLField(blank=True)

#     def __str__(self):
#         return str(self.title) if self.title else "Untitled Slide"

# # Testimonials
# class Testimonial(models.Model):
#     """
#     Represents a customer testimonial, including their name, position, content, rating,
#     profile image, and activation status.
#     """
#     RATING_CHOICES = [
#         (1, '1 Star'),
#         (2, '2 Stars'),
#         (3, '3 Stars'),
#         (4, '4 Stars'),
#         (5, '5 Stars'),
#     ]
    
#     name = models.CharField(max_length=100)
#     position = models.CharField(max_length=100)
#     content = models.TextField()
#     rating = models.IntegerField(choices=RATING_CHOICES)
#     image = models.ImageField(upload_to='testimonials/')
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.name} - {self.get_rating_display()}"

#     def stars(self):
#         return range(self.rating)


# # Clients
# class Client(models.Model):
#     """
#     Represents a client, including their name, logo, website, activation status, and creation date.
#     """
#     name = models.CharField(max_length=100)
#     logo = models.ImageField(upload_to='clients/')
#     website = models.URLField(blank=True)
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name


# # Company Overview
# class CompanyOverview(models.Model):
#     """
#     Stores information about the company's overview, including mission, vision, goals,
#     years of experience, and number of installed systems.
#     """
#     title = models.CharField(max_length=255, default="Our Commitment to Purity")
#     description = models.TextField()
#     highlight = models.TextField()
#     years_experience = models.PositiveIntegerField()
#     systems_installed = models.PositiveIntegerField()
#     customer_satisfaction = models.PositiveIntegerField()
#     mission = models.TextField()
#     vision = models.TextField()
#     goal = models.TextField()

#     def __str__(self):
#         return self.title
    

# # Team Members
# class TeamMember(models.Model):
#     """
#     Represents a team member with their name, position, bio, profile image, and display order.
#     """
#     name = models.CharField(max_length=100)
#     position = models.CharField(max_length=100)
#     bio = models.TextField()
#     image = models.ImageField(upload_to='team/')
#     order = models.PositiveIntegerField(default=0)

#     class Meta:
#         ordering = ['order']


# # Products
# class Product(models.Model):
#     """
#     Represents a product, including its name, category, features, and activation status.
#     """
#     CATEGORY_CHOICES = [
#         ('PURIFIER', 'Purification Systems'),
#         ('COMMERCIALPLANT', 'Commercial Plants'),
#         ('INDUSTRIALPLANT', 'Industrial Plants'),
#         ('PURIFIERSPAREPARTS', 'Purifier Spare Parts'),
#         ('COMMERCIALPLANTSPAREPARTS', 'Commercial Plant Spare Parts'),
#         ('INDUSTRIALPLANTSPAREPARTS', 'Industrial Plant Spare Parts'),
#     ]
    
#     name = models.CharField(max_length=200)
#     category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
#     image = models.ImageField(upload_to='products/')
#     features = models.TextField()
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name

#     @property
#     def discounted_price(self):
#         """Calculates the discounted price based on the original price and discount percentage."""
#         return self.price * (Decimal('1') - Decimal(self.discount)/Decimal('100'))

# class ProductBooking(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     company_name = models.CharField(max_length=100)
#     email = models.EmailField()
#     mobile = models.CharField(max_length=15)
#     quantity = models.PositiveIntegerField(default=1)
#     company_address = models.CharField(max_length=100)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Booking for {self.product.name} by {self.company_name}"
    

# # Services
# class Service(models.Model):
#     """
#     Represents a service offered by the company, including title, description, icon, and features.
#     """
#     ICON_CHOICES = [
#         ('fa-faucet', 'Faucet'),
#         ('fa-vial', 'Vial'),
#         ('fa-tools', 'Tools'),
#         ('fa-filter', 'Filter'),
#         ('fa-water', 'Water'),
#         ('fa-flask', 'Flask'),
#         ('fa-tachometer-alt', 'Tachometer'),
#         ('fa-tint', 'Tint'),
#         ('fa-tint-slash', 'Tint Slash'),
#         ('fa-cloud-rain', 'Cloud Rain'),
#         ('fa-cloud-showers-heavy', 'Cloud Showers Heavy'),
#         ('fa-wrench', 'Wrench'),
#         ('fa-pipe', 'Pipe'),
#         ('fa-drafting-compass', 'Drafting Compass'),
#         ('fas fa-lightbulb', 'Lightbulb'),
#         ('fas fa-industry','industry'),
#         ('fas fa-calendar-check','calendar'),
#         ('fas fa-handshake','handshake'),
#         ('fas fa-recycle','recycle'),
#         ('fas fa-coffee','coffee'),
#         ('fas fa-truck','truck'),
#         ('fas fa-cogs','cogs'),
#     ]
    
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='fa-faucet')
#     features = models.TextField(help_text="Enter features separated by new lines")
#     is_popular = models.BooleanField(default=False)
#     order = models.PositiveIntegerField(default=0)

#     class Meta:
#         ordering = ['order']

#     def get_features_list(self):
#         """Returns the features as a list split by new lines."""
#         return self.features.split('\n')

#     def __str__(self):
#         return self.title
    

# # Specifications
# class Specification(models.Model):
#     """
#     Represents specifications related to services, with an icon, title, and description.
#     """
#     ICON_CHOICES = [
#         ('fa-award', 'Award'),
#         ('fa-clock', 'Clock'),
#         ('fa-shield-alt', 'Shield'),
#         ('fa-user-tie', 'User Tie'),
#         ('fa-cogs', 'Gears'),
#         ('fa-certificate', 'Certificate'),
#         ('fa-hourglass-half', 'Hourglass'),
#         ('fa-business-time', 'Business Time'),
#         ('fa-medal', 'Medal'),
#         ('fa-check-circle', 'Check Circle'),
#         ('fa-lock', 'Lock'),
#         ('fa-user-shield', 'User Shield'),
#         ('fa-briefcase', 'Briefcase'),
#         ('fa-scroll', 'Scroll'),
#     ]
    
#     icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='fa-award')
#     title = models.CharField(max_length=100)
#     description = models.CharField(max_length=200)
#     order = models.PositiveIntegerField(default=0)

#     class Meta:
#         ordering = ['order']

#     def __str__(self):
#         return self.title    


# # Blog
# class BlogPost(models.Model):
#     """
#     Represents a blog post, including title, content, category, author information,
#     publication date, and estimated read time.
#     """
#     CATEGORY_CHOICES = [
#         ('PURIFIER', 'Purification Systems'),
#         ('COMMERCIALPLANT', 'Commercial Plants'),
#         ('INDUSTRIALPLANT', 'Industrial Plants'),
#         ('NEWS & EVENTS', 'News & Events'),
#     ]

#     title = models.CharField(max_length=255)
#     content = models.TextField()
#     category = models.CharField(max_length=100 , choices=CATEGORY_CHOICES)
#     author_name = models.CharField(max_length=100)
#     author_image = models.ImageField(upload_to='authors/', blank=True, null=True)
#     post_image = models.ImageField(upload_to='blog/')
#     post_date = models.DateField()
#     is_active = models.BooleanField(default=True)
#     read_time = models.CharField(max_length=20)  # Example: "5 min read"

#     def __str__(self):
#         return self.title
    

# # Contact Messages
# class ContactMessage(models.Model):
#     """
#     Stores messages submitted through the contact form, including sender details and the message content.
#     """
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     number = models.CharField(max_length=13)
#     subject = models.CharField(max_length=255)
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     def __str__(self):
#         return f"Message from {self.name} - {self.subject}"
    

# # Branches
# class Branch(models.Model):
#     """
#     Represents a company branch, including its name, address, phone number, and opening hours.
#     """
#     name = models.CharField(max_length=100)
#     address = models.TextField(blank=True, null=True)
#     phone = models.CharField(max_length=20)
#     opening_hours = models.CharField(max_length=255)
#     created_at = models.DateTimeField(auto_now_add=True)
#     order = models.PositiveIntegerField(default=0)
#     is_active = models.BooleanField(default=True)

#     def __str__(self):
#         return self.name    
