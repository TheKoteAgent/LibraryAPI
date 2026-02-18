from django.urls import path, include
from . import views
app_name = 'API'

urlpatterns = [
    path('authors/', views.author_list, name='author_list'),
    path('authors/<int:pk>/', views.author_detail, name='author_detail'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    path('books/', views.book_list_simple, name='book_list'),
    path('borrowings/', views.borrowing_list, name='borrowings_list'),
]