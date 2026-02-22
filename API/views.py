from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Author, Book, Borrowing
from .serializers import AuthorSerializer, BookSerializer, BorrowingSerializer,DetailedBorrowingSerializer, BookListSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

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

class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.select_related('author')
    serializer_class = BookSerializer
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

class BorrowingListCreateView(generics.ListCreateAPIView):
    serializer_class = BorrowingSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Borrowing.objects.prefetch_related('book', 'reader').all()

@api_view(['GET'])
def book_list_simple(request):
    books = Book.objects.all()
    serializer = BookListSerializer(books, many=True)
    return Response(serializer.data)




