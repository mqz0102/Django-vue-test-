// src/stores/auth.js
import { defineStore } from 'pinia'
import { authAPI } from '../api'
import router from '../router'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user') || 'null'),
    token: localStorage.getItem('access_token') || null,
  }),
  
  getters: {
    isAuthenticated: (state) => !!state.token,
  },
  
  actions: {
    async login(credentials) {
      try {
        const response = await authAPI.login(credentials)
        this.setAuthData(response.data)
        router.push('/')
        return { success: true }
      } catch (error) {
        return { 
          success: false, 
          error: error.response?.data?.error || '登录失败' 
        }
      }
    },
    
    async register(userData) {
      try {
        const response = await authAPI.register(userData)
        this.setAuthData(response.data)
        router.push('/')
        return { success: true }
      } catch (error) {
        return { 
          success: false, 
          error: error.response?.data?.error || '注册失败' 
        }
      }
    },
    
    setAuthData(data) {
      this.user = data.user
      this.token = data.access
      localStorage.setItem('access_token', data.access)
      localStorage.setItem('refresh_token', data.refresh)
      localStorage.setItem('user', JSON.stringify(data.user))
    },
    
    logout() {
      this.user = null
      this.token = null
      localStorage.clear()
      router.push('/login')
    }
  }
})