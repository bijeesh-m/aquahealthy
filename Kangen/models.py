# from django.db import models

# """
# Models for storing data related to Leveluk products, certifications, expert authors, and users.

# This module defines four models:
# - LevelukProduct: Stores information about Leveluk products.
# - Certification: Stores certification details with logos.
# - ExpertAuthor: Stores information about experts and their books/posts.
# - LevelukUser: Stores details of users who own Leveluk products.
# """

# # Create your models here.
# class Levelukprodect(models.Model):
#     """
#     Model representing a Leveluk product.

#     Attributes:
#         name (str): The name of the product.
#         image (ImageField): Image of the product, uploaded to 'levelukproduct/'.
#         features (TextField): Optional field describing the product features.
#         order (int): Order of display (default is 0).
#         created_at (DateTimeField): Timestamp when the product was added.
#     """

#     name = models.CharField(max_length=255)
#     image = models.ImageField(upload_to='levelukproduct/')
#     features = models.TextField(blank=True, null=True)
#     order = models.PositiveIntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name


# class Certification(models.Model):
#     """
#     Model representing a certification.

#     Attributes:
#         name (str): The name of the certification.
#         logo (ImageField): Logo of the certification, uploaded to 'certifications/'.
#         order (int): Order of display (default is 0).
#         created_at (DateTimeField): Timestamp when the certification was added.
#     """

#     name = models.CharField(max_length=20)
#     logo = models.ImageField(upload_to='certifications/')
#     order = models.PositiveIntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)


# class ExpertAuthor(models.Model):
#     """
#     Model representing an expert author.

#     Attributes:
#         name (str): The name of the expert author.
#         image (ImageField): Profile image of the expert, uploaded to 'experts/'.
#         book (str, optional): Name of the book authored by the expert.
#         post (str, optional): Job title or position of the expert.
#         order (int): Order of display (default is 0).
#         created_at (DateTimeField): Timestamp when the expert author was added.
#     """

#     name = models.CharField(max_length=255)
#     image = models.ImageField(upload_to='experts/')    
#     book = models.CharField(max_length=255, blank=True, null=True)
#     post = models.CharField(max_length=255, blank=True, null=True)
#     order = models.PositiveIntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name    


# class LevelukUser(models.Model):
#     """
#     Model representing a Leveluk product user.

#     Attributes:
#         name (str): The name of the user.
#         image (ImageField): Profile image of the user, uploaded to 'levelukusers/'.
#         location (str): The location of the user.
#         order (int): Order of display (default is 0).
#         created_at (DateTimeField): Timestamp when the user was added.
#     """

#     name = models.CharField(max_length=255)
#     image = models.ImageField(upload_to='levelukusers/')
#     location = models.CharField(max_length=255)
#     order = models.PositiveIntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)
