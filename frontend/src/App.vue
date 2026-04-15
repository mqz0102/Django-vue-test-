<template>
  <div id="app">
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
      <div class="container">
        <router-link class="navbar-brand" to="/">Vue博客</router-link>
        
        <button 
          class="navbar-toggler" 
          type="button" 
          data-bs-toggle="collapse" 
          data-bs-target="#navbarNav"
        >
          <span class="navbar-toggler-icon"></span>
        </button>
        
        <div class="collapse navbar-collapse" id="navbarNav">
          <ul class="navbar-nav ms-auto align-items-center">
            <!-- 已登录用户 -->
            <template v-if="authStore.isAuthenticated">
              <li class="nav-item">
                <router-link class="nav-link" to="/my-posts">
                  我的文章
                </router-link>
              </li>
              <li class="nav-item ms-2">
                <router-link class="btn btn-success btn-sm" to="/create">
                  + 新建文章
                </router-link>
              </li>
              <li class="nav-item dropdown ms-2">
                <a 
                  class="nav-link dropdown-toggle" 
                  href="#" 
                  role="button" 
                  data-bs-toggle="dropdown"
                >
                  {{ authStore.user?.username }}
                </a>
                <ul class="dropdown-menu dropdown-menu-end">
                  <li>
                    <a class="dropdown-item" href="/admin" target="_blank">
                      后台管理
                    </a>
                  </li>
                  <li><hr class="dropdown-divider"></li>
                  <li>
                    <a class="dropdown-item" href="#" @click.prevent="handleLogout">
                      退出登录
                    </a>
                  </li>
                </ul>
              </li>
            </template>
            
            <!-- 未登录用户 -->
            <template v-else>
              <li class="nav-item">
                <router-link class="nav-link" to="/login">登录</router-link>
              </li>
              <li class="nav-item">
                <router-link class="btn btn-outline-light btn-sm ms-2" to="/register">
                  注册
                </router-link>
              </li>
            </template>
          </ul>
        </div>
      </div>
    </nav>
    
    <main class="container py-4">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'

const authStore = useAuthStore()

const handleLogout = () => {
  if (confirm('确定要退出登录吗？')) {
    authStore.logout()
  }
}
</script>

<style>
body {
  background-color: #f8f9fa;
}

/* 让导航栏按钮和文字对齐 */
.navbar-nav {
  gap: 8px;
}

/* 新建文章按钮样式优化 */
.btn-success {
  padding: 0.25rem 0.75rem;
}

/* 导航链接悬停效果 */
.nav-link {
  cursor: pointer;
}
</style>