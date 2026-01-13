from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Book(models.Model):
    book_name=models.CharField(max_length=50)
    author=models.CharField(max_length=50)
    status=models.CharField(max_length=50)
    genre=models.CharField(max_length=50)
    number=models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return self.book_name

class BorrowedBook(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    book=models.ForeignKey(Book,on_delete=models.CASCADE)
    returned=models.BooleanField(default=False)
    