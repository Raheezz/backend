# accounts/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model
from core.models import Post  # ✅ adjust "core" if your posts app has a different name

User = get_user_model()


# --- Public Posts Serializer (lightweight for profile views) ---
class PublicPostSerializer(serializers.ModelSerializer):
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)
    comments_count = serializers.IntegerField(source="comments.count", read_only=True)

    class Meta:
        model = Post
        fields = ("id", "title", "content", "likes_count", "comments_count")


# --- Public User Serializer (for /auth/profile/<id>/) ---
class PublicUserSerializer(serializers.ModelSerializer):
    posts = PublicPostSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "avatar", "posts")


# --- Full User Serializer (for authenticated students editing their own profile) ---
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "bio",
            "avatar",
            "is_verified",
        )
        read_only_fields = ("id", "username", "email", "is_verified")  # students can’t edit these


# --- Registration Serializer ---
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "first_name", "last_name")

    def validate_email(self, value):
        """Allow only official college emails."""
        allowed_domain = "jamia.ac.in"
        if not value.lower().endswith(f"@{allowed_domain}"):
            raise serializers.ValidationError(
                f"Only college emails (@{allowed_domain}) are allowed for registration."
            )
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"],
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
        )
        # is_verified stays False until admin approves
        return user
