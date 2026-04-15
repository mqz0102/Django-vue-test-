// src/api/index.js
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

// 请求拦截器 - 添加token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// 响应拦截器
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // token过期，清除本地存储
      localStorage.clear()
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)


// 文章相关API
export const postAPI = {
  // 获取文章列表
  getPosts: (params) => api.get('/posts/', { params }),
  
  // 获取单篇文章
  getPost: (id) => api.get(`/posts/${id}/`),
  
  // 创建文章
  createPost: (data) => api.post('/posts/', data),
  
  // 更新文章
  updatePost: (id, data) => api.put(`/posts/${id}/`, data),
  
  // 部分更新文章
  patchPost: (id, data) => api.patch(`/posts/${id}/`, data),
  
  // 删除文章
  deletePost: (id) => api.delete(`/posts/${id}/`),
  
  // 发布文章
  publishPost: (id) => api.post(`/posts/${id}/publish/`),
  
  // 获取我的文章
  getMyPosts: () => api.get('/posts/my_posts/'),
}

// 认证相关API
export const authAPI = {
  login: (credentials) => api.post('/login/', credentials),
  register: (userData) => api.post('/register/', userData),
}

export default api