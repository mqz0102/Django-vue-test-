# Django + Vue 博客系统

[![Django CI](https://github.com/mqz0102/Django-vue-test/actions/workflows/django.yml/badge.svg)](https://github.com/mqz0102/Django-vue-test/actions/workflows/django.yml)
[![Vue CI](https://github.com/mqz0102/Django-vue-test/actions/workflows/vue.yml/badge.svg)](https://github.com/mqz0102/Django-vue-test/actions/workflows/vue.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

一个前后端分离的博客系统，后端使用 Django REST Framework 提供 API，前端使用 Vue 3 + Vite 构建。

## 📸 项目预览

> 可以在这里放项目截图

## ✨ 功能特点

### 用户系统
- ✅ 用户注册
- ✅ 用户登录（JWT 认证）
- ✅ 权限控制（只有作者可编辑/发布自己的文章）

### 文章管理
- ✅ 文章的增删改查
- ✅ 草稿/发布状态管理
- ✅ 文章搜索功能
- ✅ 我的文章列表（包括草稿）

### 技术亮点
- 前后端完全分离
- RESTful API 设计
- JWT 无状态认证
- 响应式界面（Bootstrap 5）

## 🛠 技术栈

### 后端
| 技术 | 说明 |
|------|------|
| Django 5.x | Web 框架 |
| Django REST Framework | RESTful API |
| Simple JWT | JWT 认证 |
| SQLite | 数据库 |

### 前端
| 技术 | 说明 |
|------|------|
| Vue 3 | 前端框架 |
| Vite | 构建工具 |
| Vue Router | 路由管理 |
| Pinia | 状态管理 |
| Axios | HTTP 请求 |
| Bootstrap 5 | UI 框架 |

## 📁 项目结构
Django-vue-test/
├── myproject/ # Django 后端
│ ├── manage.py # Django 管理脚本
│ ├── requirements.txt # Python 依赖
│ ├── myproject/ # 项目配置
│ │ ├── settings.py # 配置文件
│ │ └── urls.py # 主路由
│ ├── blog/ # 博客应用
│ │ ├── models.py # 数据模型
│ │ ├── serializers.py # 序列化器
│ │ ├── views.py # API 视图
│ │ └── urls.py # 应用路由
│ └── db.sqlite3 # 数据库（运行时生成）
│
├── frontend/ # Vue 前端
│ ├── src/
│ │ ├── api/ # API 请求封装
│ │ ├── views/ # 页面组件
│ │ ├── stores/ # Pinia 状态
│ │ └── router/ # 路由配置
│ ├── package.json # Node 依赖
│ └── vite.config.js # Vite 配置
│
├── .github/workflows/ # GitHub Actions
├── .gitignore
└── README.md

## 🚀 快速开始

### 前提条件

- Python 3.10+
- Node.js 18+
- npm

### 1️⃣ 克隆项目

```bash
git clone https://github.com/mqz0102/Django-vue-test.git
cd Django-vue-test

### 后端配置
# 进入后端目录
cd myproject

# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# 安装 Python 依赖
pip install -r requirements.txt

# 运行数据库迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 启动 Django 服务器
python manage.py runserver
### 前端
# 回到项目根目录
cd Django-vue-test/frontend

# 安装 Node 依赖
npm install

# 启动 Vite 开发服务器
npm run dev