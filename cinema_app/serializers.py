from rest_framework import serializers
from .models import Category, Movie

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','title']
class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields=[
            'id',
            'user',
            'title',
            'description',
            'genre',
            'director',
            'cast',
            'year',
            'status',
        ]
        read_only_fields = ['status',]