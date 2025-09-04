from django.db import models

# Create your models here.
class OriginalTitle(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title


class BookType(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title


class Author(models.Model):
    full_name = models.CharField(max_length=255)

    def __str__(self):
        return self.full_name


class Book(models.Model):
    title = models.CharField(max_length=255)
    original_title = models.OneToOneField(OriginalTitle,  on_delete=models.CASCADE)
    book_types= models.ManyToManyField(BookType)
    description = models.TextField()
    authors = models.ManyToManyField(Author)

    def __str__(self):
        return self.title

