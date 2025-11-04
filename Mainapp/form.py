# from django import forms
# from .models import ContactMessage, Testimonial, ProductBooking

# """
# This module defines Django forms for handling user input related to contact messages and testimonials.
# """

# class BookingForm(forms.ModelForm):
#     class Meta:
#         model = ProductBooking
#         fields = ['company_name','company_address' ,'email', 'mobile', 'quantity']
#         widgets = {
#             'product': forms.HiddenInput(),
#         }

# class ContactMessageForm(forms.ModelForm):
#     """
#     Form for users to submit contact messages.
#     Fields include name, email, phone number, subject, and message.
#     """
#     class Meta:
#         model = ContactMessage
#         fields = ['name', 'email', 'number', 'subject', 'message']


# class TestimonialForm(forms.ModelForm):
#     """
#     Form for users to submit testimonials.
#     Fields include name, position, content, rating, and image.
#     """
#     class Meta:
#         model = Testimonial
#         fields = ['name', 'position', 'content', 'rating', 'image']
#         widgets = {
#             'content': forms.Textarea(attrs={'rows': 4}),
#             'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
#         }
