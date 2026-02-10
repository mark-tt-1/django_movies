from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    title=models.CharField(max_length=128)

    def __str__(self):
        return self.title


class Movie(models.Model):
    STATUS_CHOICES=[
        ("ban","Ban"),
        ("unban","Unban"),       
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_name")
    title=models.CharField(max_length=128)
    description=models.CharField(max_length=300)
    genre=models.CharField(max_length=64)
    director=models.CharField(max_length=128)
    cast=models.CharField(max_length=256)
    year=models.IntegerField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="unban")

    def __str__(self):
        return self.title




    