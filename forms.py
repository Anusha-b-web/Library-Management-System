from django import forms
from .models import Book
from django.contrib.auth.models import User

# ------------------ BOOK FORM ------------------
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author']  # remove 'description' if it doesn't exist

# ------------------ USER FORM ------------------
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'is_active', 'is_staff']
