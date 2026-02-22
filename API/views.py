from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Author, Book, Borrowing
from .serializers import AuthorSerializer, BookSerializer, BorrowingSerializer,DetailedBorrowingSerializer, BookListSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from .filters import BookFilter, BorrowingFilter, AvailableBooksFilterBackend, ActiveBorrowingsFilterBackend, MinPagesFilterBackend
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination

class BookPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 20
    page_query_param = 'page'

class AuthorListCreateView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminUser]
        return [AllowAny]

class AuthorDetailedUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser]
        return [AllowAny]
class BookSearchAPIView(generics.ListAPIView):
    queryset = Book.objects.select_related('author')
    serializer_class = BookSerializer
    filter_backends = [SearchFilter]
    search_fields = ['=title', '^description', 'author__name']

class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.select_related('author').order_by('pk')
    serializer_class = BookSerializer
    filterset_class = BookFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter, MinPagesFilterBackend,]
    search_fields = ['title', 'description', 'author__name']
    ordering_fields = ['title', 'published_date', 'pages', 'available_copies']
    ordering = ['-published_date']
    pagination_class = BookPagination
    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminUser]
        return [AllowAny]

class BookDetailUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.select_related('author')
    serializer_class = BookSerializer
    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser]
        return [AllowAny]

class AvailableBooksAPIView(generics.ListAPIView):
    queryset = Book.objects.select_related('author').order_by('pk')
    serializer_class = BookSerializer
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
        AvailableBooksFilterBackend,
    ]
    filterset_class = BookFilter
    search_fields = ['title', 'author__name']
    ordering_fields = ['title', 'published_date']

class ActiveBorrowingsAPIView(generics.ListAPIView):
    queryset = Borrowing.objects.prefetch_related('book', 'reader').order_by('-borrowed_date')
    serializer_class = BorrowingSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        ActiveBorrowingsFilterBackend,
    ]
    filterset_class = BorrowingFilter
    search_fields = ['reader__username', 'book__title']

class BorrowingListCreateView(generics.ListCreateAPIView):
    serializer_class = BorrowingSerializer
    permission_classes = [IsAuthenticated]
    filterset_class = BorrowingFilter
    def get_queryset(self):
        return Borrowing.objects.prefetch_related('book', 'reader').all()

@api_view(['GET'])
def book_list_simple(request):
    books = Book.objects.all()
    serializer = BookListSerializer(books, many=True)
    return Response(serializer.data)




