from django.contrib import admin
from . models import Book
# Register your models here.

class BookView(admin.ModelAdmin):
    list_display=(
        'book_name',
        'author',
        'status',
        'genre'
    )
    
admin.site.register(Book,BookView)