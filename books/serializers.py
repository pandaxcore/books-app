
from rest_framework import serializers
from .models import Book, OriginalTitle


class OriginalTitleSerializer(serializers.ModelSerializer):
    class Meta:
        model = OriginalTitle
        fields = ['id','title']


class BookSerializer(serializers.ModelSerializer):
    original_title = OriginalTitleSerializer(many=False)
    
    class Meta:
        model = Book
        fields = ['title', 'description', 'original_title']

    def create(self, validated_data):
        original_title_data = validated_data.pop('original_title')
        original_title = OriginalTitle.objects.create(**original_title_data)
        book = Book.objects.create(original_title = original_title, **validated_data)
        return book
    
    def update(self, instance, validated_data):
        original_title_data = validated_data.pop('original_title', None)
        instance.title = validated_data.get('title', instance.title)
        instance.description = validated_data.get('description', instance.description)
        instance.save()

        if original_title_data:
            original = instance.original_title
            original.title = original_title_data.get('title', original.title)
            original.save()

        return instance
