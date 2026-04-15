# blog/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    # 不要添加 author_id 字段，因为它可能导致冲突
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author', 
                  'created_date', 'published_date']
        read_only_fields = ['created_date']
    
    def create(self, validated_data):
        # 从 context 中获取当前用户
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            validated_data['author'] = request.user
        return super().create(validated_data)