from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.generic import TemplateView

from .models import Post
from .serializers import PostSerializer, RegisterSerializer


class RegisterView(TemplateView):
    template_name = 'app/register.html'


# API: регистрация
class RegisterAPIView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {"id": user.id, "username": user.username},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# API: список и создание постов
class PostListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Post.objects.select_related('author').order_by('-created_at')
        search = self.request.GET.get('search')
        if search:
            qs = qs.filter(text__icontains=search)
        return qs

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


# API: только мои посты
class MyPostsAPIView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user).order_by('-created_at')


# ================================
# Templates (просто отображение HTML)
# ================================
class IndexView(TemplateView):
    template_name = 'app/main.html'


class CreatePostView(TemplateView):
    template_name = 'app/create_post.html'


class MyPostsView(TemplateView):
    template_name = 'app/my_posts.html'


# ================================
# AJAX login/logout API
# ================================
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def ajax_login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        return JsonResponse({
            'ok': True,
            'username': user.username
        })

    return JsonResponse({
        'ok': False,
        'error': 'Неверные учётные данные',
    }, status=400)


@api_view(['POST'])
def ajax_logout(request):
    logout(request)
    return JsonResponse({'ok': True})
