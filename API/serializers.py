from rest_framework import serializers
from .models import Author, Book, Borrowing, Reader
from datetime import date
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'bio', 'birth_date', 'photo']

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(many=False, read_only=True)
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'isbn', 'published_date', 'pages', 'cover', 'available_copies', 'is_available']

class BorrowingSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True, max_length=300)
    reader_name = serializers.CharField(source='reader.username', read_only=True)
    class Meta:
        model = Borrowing
        fields = ['id', 'book_title', 'reader_name', 'borrowed_date','return_date', 'is_returned']

class ReaderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reader
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class DetailedBorrowingSerializer(serializers.ModelSerializer):
    book = BookSerializer(read_only=True)
    reader = ReaderSerializer(read_only=True)

    class Meta:
        model = Borrowing
        fields = ['id', 'book', 'reader', 'borrowed_date', 'return_date', 'is_returned', 'days_borrowed']

    def get_days_borrowed(self, obj):
        end_date = obj.return_date if obj.is_returned and obj.return_date else date.today()
        delta = end_date - obj.borrowed_date
        return delta.days

class BookListSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.name', read_only=True)
    author_birth_year = serializers.IntegerField(source='author.birth_date.year', read_only=True)
    is_available = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author_name', 'author_birth_year',
            'pages', 'available_copies', 'is_available'
        ]

    def get_is_available(self, obj):
        return obj.available_copies > 0