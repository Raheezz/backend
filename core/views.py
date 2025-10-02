# core/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import HttpResponse

from .models import Post, Comment, Like
from .serializers import PostSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly, IsVerifiedOrReadOnly


def index(request):
    return HttpResponse("Hello, Jamia Project Magazine Backend is working 🚀")


class PostViewSet(viewsets.ModelViewSet):
    queryset = (
        Post.objects.all()
        .select_related("author")
        .prefetch_related("comments__author", "likes")
        .order_by("-created_at")
    )
    serializer_class = PostSerializer
    permission_classes = [IsVerifiedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsVerifiedOrReadOnly])
    def toggle_like(self, request, pk=None):
        post = self.get_object()
        user = request.user
        like, created = Like.objects.get_or_create(post=post, user=user)

        if not created:
            like.delete()
            return Response(
                {"liked": False, "likes_count": post.likes.count()},
                status=status.HTTP_200_OK,
            )

        return Response(
            {"liked": True, "likes_count": post.likes.count()},
            status=status.HTTP_201_CREATED,
        )


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().select_related("author", "post").order_by("created_at")
    serializer_class = CommentSerializer
    permission_classes = [IsVerifiedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
