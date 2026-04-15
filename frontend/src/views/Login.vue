<!-- src/views/Login.vue -->
<template>
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="card">
        <div class="card-body">
          <h2 class="card-title text-center mb-4">登录</h2>
          
          <form @submit.prevent="handleLogin">
            <div class="mb-3">
              <label class="form-label">用户名</label>
              <input 
                type="text" 
                class="form-control" 
                v-model="form.username"
                required
              />
            </div>
            
            <div class="mb-3">
              <label class="form-label">密码</label>
              <input 
                type="password" 
                class="form-control" 
                v-model="form.password"
                required
              />
            </div>
            
            <div v-if="error" class="alert alert-danger">
              {{ error }}
            </div>
            
            <button type="submit" class="btn btn-primary w-100" :disabled="loading">
              {{ loading ? '登录中...' : '登录' }}
            </button>
            
            <div class="text-center mt-3">
              还没有账号？
              <router-link to="/register">立即注册</router-link>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const form = ref({
  username: '',
  password: ''
})
const error = ref('')
const loading = ref(false)

const handleLogin = async () => {
  loading.value = true
  error.value = ''
  
  const result = await authStore.login(form.value)
  
  if (!result.success) {
    error.value = result.error
  }
  
  loading.value = false
}
</script>