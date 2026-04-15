# blog/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# 创建路由器
router = DefaultRouter()
router.register(r'posts', views.PostViewSet, basename='post')

urlpatterns = [
    # API 路由
    path('', include(router.urls)),
    
    # 认证相关
    path('login/', views.LoginView.as_view(), name='login'),
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # DRF 认证（用于可浏览API）
    path('auth/', include('rest_framework.urls', namespace='rest_framework')),
]