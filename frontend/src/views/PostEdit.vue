<!-- frontend/src/views/PostEdit.vue -->
<template>
  <div class="row justify-content-center">
    <div class="col-md-8">
      <div class="card">
        <div class="card-body">
          <h2 class="card-title mb-4">{{ isEdit ? '编辑文章' : '新建文章' }}</h2>
          
          <form @submit.prevent="handleSubmit">
            <div class="mb-3">
              <label class="form-label">标题</label>
              <input 
                type="text" 
                class="form-control" 
                v-model="form.title"
                placeholder="请输入文章标题"
                required
              />
            </div>
            
            <div class="mb-3">
              <label class="form-label">内容</label>
              <textarea 
                class="form-control" 
                v-model="form.content"
                rows="12"
                placeholder="请输入文章内容"
                required
              ></textarea>
            </div>
            
            <div v-if="error" class="alert alert-danger">
              {{ error }}
            </div>
            
            <div class="d-flex gap-2">
              <button 
                type="submit" 
                class="btn btn-primary" 
                :disabled="loading"
              >
                {{ loading ? '保存中...' : (isEdit ? '更新' : '保存为草稿') }}
              </button>
              
              <button 
                v-if="!isEdit"
                type="button" 
                class="btn btn-success" 
                @click="handlePublish"
                :disabled="loading"
              >
                {{ loading ? '发布中...' : '直接发布' }}
              </button>
              
              <button 
                v-if="isEdit && !post?.published_date"
                type="button" 
                class="btn btn-success" 
                @click="publishPost"
                :disabled="loading"
              >
                发布文章
              </button>
              
              <router-link to="/" class="btn btn-outline-secondary">
                取消
              </router-link>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { postAPI } from '../api'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const form = ref({
  title: '',
  content: ''
})
const post = ref(null)
const loading = ref(false)
const error = ref('')

const isEdit = computed(() => !!route.params.id)

// 获取文章详情（编辑模式）
const fetchPost = async () => {
  if (!isEdit.value) return
  
  loading.value = true
  try {
    const response = await postAPI.getPost(route.params.id)
    post.value = response.data
    
    // 检查权限
    if (post.value.author_id !== authStore.user?.id) {
      alert('没有权限编辑此文章')
      router.push('/')
      return
    }
    
    form.value = {
      title: post.value.title,
      content: post.value.content
    }
  } catch (err) {
    console.error('获取文章失败:', err)
    error.value = '获取文章失败'
  } finally {
    loading.value = false
  }
}

// 提交表单（保存草稿或更新）
const handleSubmit = async () => {
  loading.value = true
  error.value = ''
  
  try {
    if (isEdit.value) {
      // 更新文章
      await postAPI.updatePost(route.params.id, form.value)
      alert('文章已更新')
      router.push(`/post/${route.params.id}`)
    } else {
      // 创建文章（草稿）
      const response = await postAPI.createPost(form.value)
      alert('文章已保存为草稿')
      router.push('/my-posts')
    }
  } catch (err) {
    console.error('保存失败:', err)
    error.value = err.response?.data?.error || '保存失败'
  } finally {
    loading.value = false
  }
}

// 直接发布（新建时）
const handlePublish = async () => {
  loading.value = true
  error.value = ''
  
  try {
    // 创建文章
    const response = await postAPI.createPost(form.value)
    // 发布文章
    await postAPI.publishPost(response.data.id)
    alert('文章已发布')
    router.push(`/post/${response.data.id}`)
  } catch (err) {
    console.error('发布失败:', err)
    error.value = err.response?.data?.error || '发布失败'
  } finally {
    loading.value = false
  }
}

// 发布已存在的文章（编辑时）
const publishPost = async () => {
  if (!confirm('确定要发布这篇文章吗？')) return
  
  loading.value = true
  error.value = ''
  
  try {
    await postAPI.publishPost(route.params.id)
    alert('文章已发布')
    router.push(`/post/${route.params.id}`)
  } catch (err) {
    console.error('发布失败:', err)
    error.value = err.response?.data?.error || '发布失败'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  // 检查登录状态
  if (!authStore.isAuthenticated) {
    alert('请先登录')
    router.push('/login')
    return
  }
  
  fetchPost()
})
</script>

<style scoped>
.card {
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.btn {
  min-width: 100px;
}
</style>