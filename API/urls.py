from django.urls import path, include
from . import views
app_name = 'API'

urlpatterns = [
    path('authors/', views.AuthorListCreateView.as_view(), name='author_list'),
    path('authors/<int:pk>/', views.AuthorDetailedUpdateDestroyView.as_view(), name='author_detail'),
    path('books/<int:pk>/', views.BookDetailUpdateDestroyView.as_view(), name='book_detail'),
    path('books/', views.BookListCreateView.as_view(), name='book_list'),
    path('borrowings/', views.BorrowingListCreateView.as_view(), name='borrowings_list'),
    path('books/search/', views.BookSearchAPIView.as_view(), name='book_search'),
    path('books/available/', views.AvailableBooksAPIView.as_view(), name='available_books'),
    path('borrowings/active/', views.ActiveBorrowingsAPIView.as_view(), name='active_borrowings'),
]