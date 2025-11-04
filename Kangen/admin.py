# from django.contrib import admin
# from .models import Levelukprodect, Certification, ExpertAuthor, LevelukUser

# """
# Django Admin configuration for managing Leveluk products, certifications, expert authors, and users.

# This module registers the models in the Django admin panel and customizes their display.
# """

# # Register your models here.

# class AdminLevelukprodect(admin.ModelAdmin):
#     """
#     Admin configuration for Levelukprodect model.

#     Displays the following fields in the admin panel:
#     - id
#     - name
#     - image
#     - features
#     - order
#     - created_at
#     """
#     list_display = ('id', 'name', 'image', 'features', 'order', 'created_at')


# class AdminCertification(admin.ModelAdmin):
#     """
#     Admin configuration for Certification model.

#     Displays the following fields in the admin panel:
#     - id
#     - name
#     - logo
#     - order
#     - created_at
#     """
#     list_display = ('id', 'name', 'logo', 'order', 'created_at')


# class AdminExpertAuthor(admin.ModelAdmin):
#     """
#     Admin configuration for ExpertAuthor model.

#     Displays the following fields in the admin panel:
#     - id
#     - name
#     - image
#     - book
#     - order
#     - created_at
#     """
#     list_display = ('id', 'name', 'image', 'book', 'order', 'created_at')


# class LevelukUsersAdmin(admin.ModelAdmin):
#     """
#     Admin configuration for LevelukUser model.

#     Displays the following fields in the admin panel:
#     - id
#     - name
#     - image
#     - location
#     - order
#     - created_at

#     Features:
#     - Filters by created_at.
#     - Searchable by name and location.
#     """
#     list_display = ('id', 'name', 'image', 'location', 'order', 'created_at')
#     list_filter = ('created_at',)
#     search_fields = ('name', 'location')


# # Register models with custom admin configurations
# admin.site.register(Levelukprodect, AdminLevelukprodect)
# admin.site.register(Certification, AdminCertification)
# admin.site.register(ExpertAuthor, AdminExpertAuthor)
# admin.site.register(LevelukUser, LevelukUsersAdmin)
