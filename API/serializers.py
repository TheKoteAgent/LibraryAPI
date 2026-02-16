from rest_framework import serializers
from .models import Author, Book, Borrowing

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'bio', 'birth_date', 'photo']

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'isbn', 'published_date', 'pages', 'cover', 'available_copies', 'is_available']

class BorrowingSerializer(serializers.ModelSerializer):
    book_title = BookSerializer(source='book.title', read_only=True)
    reader_name = AuthorSerializer(source='reader.username', read_only=True)
    def days_borrowed(self, obj):
        from datetime import date
        if obj.is_returned and obj.return_date:
            delta = obj.return_date - obj.borrowed_date
        else:
            delta = date.today() - obj.borrowed_date
        return delta.days
    class Meta:
        model = Borrowing
        fields = ['id', 'book_title', 'reader_name', 'borrowed_date','return_date', 'is_returned', 'days_borrowed']
