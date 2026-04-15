<!-- src/views/Register.vue -->
<template>
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="card">
        <div class="card-body">
          <h2 class="card-title text-center mb-4">注册</h2>
          
          <form @submit.prevent="handleRegister">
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
              <label class="form-label">邮箱</label>
              <input 
                type="email" 
                class="form-control" 
                v-model="form.email"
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
            
            <div class="mb-3">
              <label class="form-label">确认密码</label>
              <input 
                type="password" 
                class="form-control" 
                v-model="form.confirmPassword"
                required
              />
            </div>
            
            <div v-if="error" class="alert alert-danger">
              {{ error }}
            </div>
            
            <button type="submit" class="btn btn-primary w-100" :disabled="loading">
              {{ loading ? '注册中...' : '注册' }}
            </button>
            
            <div class="text-center mt-3">
              已有账号？
              <router-link to="/login">立即登录</router-link>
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
  email: '',
  password: '',
  confirmPassword: ''
})
const error = ref('')
const loading = ref(false)

const handleRegister = async () => {
  if (form.value.password !== form.value.confirmPassword) {
    error.value = '两次输入的密码不一致'
    return
  }
  
  loading.value = true
  error.value = ''
  
  const result = await authStore.register({
    username: form.value.username,
    email: form.value.email,
    password: form.value.password
  })
  
  if (!result.success) {
    error.value = result.error
  }
  
  loading.value = false
}
</script>