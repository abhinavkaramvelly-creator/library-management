from rest_framework import serializers
from django.contrib.auth.models import User
from django.utils import timezone
from.models import Book


# User Registration Serializer
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


# Book Serializer
class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Title should not be empty.")
        return value

    def validate_author(self, value):
        if not value.strip():
            raise serializers.ValidationError("Author should not be empty.")
        return value

    def validate_category(self, value):
        if not value.strip():
            raise serializers.ValidationError("Category should not be empty.")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_published_year(self, value):
        current_year = timezone.localdate().year

        if value > current_year:
            raise serializers.ValidationError(
                "Published year cannot be greater than current year."
            )
        return value