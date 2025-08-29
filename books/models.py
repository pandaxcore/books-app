from django.db import models

# Create your models here.
class OriginalTitle(models.Model):
    title = models.CharField(max_length=255)


class BookType(models.Model):
    title = models.CharField(max_length=255)


class Author(models.Model):
    full_name = models.CharField(max_length=255)


class Book(models.Model):
    title = models.CharField(max_length=255)
    original_title = models.OneToOneField(OriginalTitle, on_delete=models.CASCADE)
    book_types= models.ManyToManyField(BookType)
    description = models.TextField()
    authors = models.ManyToManyField(Author)


