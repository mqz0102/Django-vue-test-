# blog/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Post
from .serializers import PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        """根据 action 返回不同的 queryset"""
        user = self.request.user
        
        # 基础查询：所有文章
        queryset = Post.objects.all()
        
        # 列表页：只显示已发布的
        if self.action == 'list':
            queryset = queryset.filter(published_date__isnull=False)
        
        # 我的文章：显示当前用户的所有文章
        elif self.action == 'my_posts':
            if user.is_authenticated:
                queryset = queryset.filter(author=user)
            else:
                queryset = Post.objects.none()
        
        # 搜索功能
        search = self.request.query_params.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | 
                Q(content__icontains=search)
            )
        
        return queryset.order_by('-created_date')
    
    def get_object(self):
        """获取单个文章时的权限检查"""
        obj = super().get_object()
        
        # 如果是草稿，只有作者本人可以查看
        if not obj.published_date and obj.author != self.request.user:
            raise PermissionDenied("这篇文章尚未发布，只有作者可以查看")
        
        return obj
    
    def perform_create(self, serializer):
        """创建文章"""
        serializer.save(author=self.request.user)
        print(f"✅ 文章已创建")
    
    @action(detail=True, methods=['post'])
    def publish(self, request, pk=None):
        """发布文章"""
        post = self.get_object()
        
        # 权限检查
        if post.author != request.user:
            return Response(
                {'error': '没有权限发布此文章'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        # 检查是否已发布
        if post.published_date:
            return Response(
                {'error': '文章已经发布过了'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 发布
        post.publish()
        print(f"🎉 文章已发布: ID={post.id}")
        
        serializer = self.get_serializer(post)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_posts(self, request):
        """获取当前用户的文章（包括草稿）"""
        if not request.user.is_authenticated:
            return Response(
                {'error': '请先登录'}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        queryset = self.get_queryset()
        
        # 分页
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class LoginView(APIView):
    """登录视图"""
    permission_classes = [permissions.AllowAny]
    authentication_classes = []
    
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        if not username or not password:
            return Response(
                {'error': '用户名和密码不能为空'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = authenticate(username=username, password=password)
        
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
            })
        
        return Response(
            {'error': '用户名或密码错误'}, 
            status=status.HTTP_401_UNAUTHORIZED
        )


class RegisterView(APIView):
    """注册视图"""
    permission_classes = [permissions.AllowAny]
    authentication_classes = []
    
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email', '')
        
        if not username or not password:
            return Response(
                {'error': '用户名和密码不能为空'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'error': '用户名已存在'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )
        
        refresh = RefreshToken.for_user(user)
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            }
        }, status=status.HTTP_201_CREATED)