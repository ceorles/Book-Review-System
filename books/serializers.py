from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'rating', 'is_featured']

    def validate_rating(self, value):
        """Ensure rating is between 0 and 5."""
        if not 0 <= value <= 5:
            raise serializers.ValidationError("Rating must be between 0 and 5.")
        return value

    def validate_title(self, value):
        """Ensure title is not empty."""
        if not value.strip():
            raise serializers.ValidationError("Title cannot be blank.")
        return value

    def validate_author(self, value):
        """Ensure author is not empty."""
        if not value.strip():
            raise serializers.ValidationError("Author cannot be blank.")
        return value
