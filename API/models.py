from django.contrib.auth.models import AbstractUser
from django.db import models

class Reader(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    registration_date = models.DateField(auto_now_add=True)

class Author(models.Model):
    name = models.CharField(max_length=50)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(blank=True)
    photo = models.ImageField(upload_to='authors/', blank=True)

    def __str__(self):
        return f'Author - {self.name}'

class Book(models.Model):
    title = models.CharField(max_length=300)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    description = models.TextField()
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    pages = models.PositiveIntegerField()
    cover = models.ImageField(upload_to='books/', blank=True)
    available_copies = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'Book - {self.title}'

    @property
    def is_available(self):
        return self.available_copies > 0

class Borrowing(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrowings')
    reader = models.ForeignKey(Reader, on_delete=models.CASCADE, related_name='borrowings')
    borrowed_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(blank=True)
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return f'Book - {self.book}, reader - {self.reader}, is returned - {self.is_returned}'

    @property
    def days_borrowed(self):
        return self.borrowed_date - self.return_date


