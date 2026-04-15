#!/usr/bin/env python
"""初始化演示数据"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post
from django.utils import timezone

def init_demo():
    # 创建演示用户
    if not User.objects.filter(username='demo').exists():
        demo_user = User.objects.create_user(
            username='demo',
            password='demo123',
            email='demo@example.com'
        )
        print("✅ 创建演示用户: demo / demo123")
    else:
        demo_user = User.objects.get(username='demo')
    
    # 创建演示文章
    demo_posts = [
        {
            'title': '欢迎使用 Django Vue 博客系统',
            'content': '''这是一个前后端分离的博客系统。

## 功能特点
- 用户注册/登录
- 文章增删改查
- 草稿/发布功能
- 权限控制

## 快速开始
1. 使用 demo/demo123 登录
2. 点击"新建文章"开始写作
3. 发布你的第一篇文章！

## 技术栈
- 后端：Django + DRF
- 前端：Vue 3 + Vite
- 认证：JWT''',
        },
        {
            'title': 'Markdown 语法示例',
            'content': '''# 一级标题
## 二级标题
### 三级标题

**粗体文字**
*斜体文字*

- 列表项 1
- 列表项 2
- 列表项 3

[链接示例](https://github.com)

> 引用文字示例

`行内代码`''',
        },
        {
            'title': '关于本项目',
            'content': '''这是一个学习 Django + Vue 前后端分离的示例项目。

项目特点：
1. 完整的用户认证系统
2. 文章管理功能
3. 前后端分离架构
4. RESTful API 设计

欢迎 Star ⭐️ 和 Fork！''',
        }
    ]
    
    for post_data in demo_posts:
        post, created = Post.objects.get_or_create(
            title=post_data['title'],
            author=demo_user,
            defaults={
                'content': post_data['content'],
                'published_date': timezone.now()
            }
        )
        if created:
            print(f"✅ 创建文章: {post.title}")
        else:
            print(f"⏭️ 文章已存在: {post.title}")
    
    print(f"\n🎉 演示数据初始化完成！")
    print(f"   共 {Post.objects.filter(author=demo_user).count()} 篇文章")

if __name__ == '__main__':
    init_demo()
