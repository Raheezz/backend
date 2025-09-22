# core/serializers.py
from rest_framework import serializers
from .models import Post, Comment, Like
from django.contrib.auth import get_user_model
User = get_user_model()
from accounts.serializers import UserSerializer

class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ("id", "post", "author", "content", "created_at")
        read_only_fields = ("author", "created_at")

class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)

    class Meta:
        model = Post
        fields = ("id", "title", "slug", "content", "image", "author", "created_at", "updated_at", "comments", "likes_count")
        read_only_fields = ("author", "slug", "created_at", "updated_at", "comments", "likes_count")

    def validate_image(self, image):
        # simple validation: max 5MB
        max_size = 5 * 1024 * 1024
        if image.size > max_size:
            raise serializers.ValidationError("Image is too large (max 5 MB).")
        return image
