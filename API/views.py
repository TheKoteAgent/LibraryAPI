from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Author, Book, Borrowing
from .serializers import AuthorSerializer, BookSerializer, BorrowingSerializer,DetailedBorrowingSerializer, BookListSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404

@api_view(['GET'])
def author_list(request):
    authors = Author.objects.all()
    serializer = AuthorSerializer(authors, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    serializer = AuthorSerializer(author)
    return Response(serializer.data)

@api_view(['GET'])
def book_list(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    serializer = BookSerializer(book)
    return Response(serializer.data)

@api_view(['GET'])
def borrowing_list(request):
    borrowings = Borrowing.objects.all()
    serializer = DetailedBorrowingSerializer(borrowings, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_list_simple(request):
    books = Book.objects.all()
    serializer = BookListSerializer(books, many=True)
    return Response(serializer.data)




