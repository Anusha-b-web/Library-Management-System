from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.books_list, name='books_list'),
    path('books/add/', views.add_book, name='add_book'),
    path('books/edit/<int:pk>/', views.edit_book, name='edit_book'),
    path('books/delete/<int:pk>/', views.delete_book, name='delete_book'),

    path('users/', views.users_list, name='users_list'),
    path('users/edit/<int:pk>/', views.edit_user, name='edit_user'),
    path('users/delete/<int:pk>/', views.delete_user, name='delete_user'),

    path('groups/', views.groups_list, name='groups_list'),
    path('groups/edit/<int:pk>/', views.edit_group, name='edit_group'),
    path('groups/delete/<int:pk>/', views.delete_group, name='delete_group'),
]
