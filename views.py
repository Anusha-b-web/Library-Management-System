from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User, Group
from .models import Book
from .forms import BookForm

# Home page
def home(request):
    return render(request, 'base.html')

# ====== BOOKS ======
def books_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books_list')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form})

def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'edit_book.html', {'form': form})

def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('books_list')

# ====== USERS ======
def users_list(request):
    users = User.objects.all()
    return render(request, 'users_list.html', {'users': users})

def edit_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()
        return redirect('users_list')
    return render(request, 'edit_user.html', {'user': user})

def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect('users_list')

# ====== GROUPS ======
def groups_list(request):
    groups = Group.objects.all()
    return render(request, 'groups_list.html', {'groups': groups})

def edit_group(request, pk):
    group = get_object_or_404(Group, pk=pk)
    if request.method == "POST":
        group.name = request.POST.get('name')
        group.save()
        return redirect('groups_list')
    return render(request, 'edit_group.html', {'group': group})

def delete_group(request, pk):
    group = get_object_or_404(Group, pk=pk)
    group.delete()
    return redirect('groups_list')


import os

# Prints the full file and folder path in PowerShell when Django loads this file
print("📁 Current file path:", os.path.abspath(__file__))
print("📂 Current directory:", os.path.dirname(os.path.abspath(__file__)))
