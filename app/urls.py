from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='main'),
    path('create/', views.CreatePostView.as_view(), name='create_post'),
    path('my-posts/', views.MyPostsView.as_view(), name='my_posts'),

    # страница регистрации (исправлено)
    path('register/', views.RegisterView.as_view(), name='register'),

    # auth ajax
    path('api/login/', views.ajax_login, name='ajax_login'),
    path('api/logout/', views.ajax_logout, name='ajax_logout'),
    path('api/register/', views.RegisterAPIView.as_view(), name='api_register'),

    # posts API
    path('api/posts/', views.PostListCreateAPIView.as_view(), name='api_posts'),
    path('api/posts/mine/', views.MyPostsAPIView.as_view(), name='api_my_posts'),
]
