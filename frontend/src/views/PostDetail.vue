<template>
  <div>
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary"></div>
    </div>
    
    <div v-else-if="post">
      <article>
        <div class="d-flex justify-content-between align-items-start mb-3">
          <h1>{{ post.title }}</h1>
          <div v-if="canEdit" class="btn-group">
            <router-link :to="`/post/${post.id}/edit`" class="btn btn-warning">
              编辑
            </router-link>
            <button class="btn btn-danger" @click="handleDelete">删除</button>
          </div>
        </div>
        
        <p class="text-muted">
          作者：{{ post.author_name }} | 
          发布时间：{{ formatDate(post.published_date) }}
        </p>
        <hr>
        <div class="content mb-4" style="white-space: pre-wrap;">
          {{ post.content }}
        </div>
        
        <div class="mt-4">
          <router-link to="/" class="btn btn-secondary">返回首页</router-link>
        </div>
      </article>
    </div>
    
    <div v-else class="text-center py-5">
      <h3>文章不存在</h3>
      <router-link to="/" class="btn btn-primary">返回首页</router-link>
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

const post = ref(null)
const loading = ref(true)

const canEdit = computed(() => {
  return authStore.user?.id === post.value?.author_id
})

const formatDate = (dateStr) => {
  if (!dateStr) return '未发布'
  return new Date(dateStr).toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const fetchPost = async () => {
  loading.value = true
  try {
    const response = await postAPI.getPost(route.params.id)
    post.value = response.data
  } catch (error) {
    console.error('获取文章失败:', error)
    post.value = null
  } finally {
    loading.value = false
  }
}

const handleDelete = async () => {
  if (!confirm('确定要删除这篇文章吗？')) return
  
  try {
    await postAPI.deletePost(post.value.id)
    alert('删除成功')
    router.push('/')
  } catch (error) {
    alert('删除失败：' + (error.response?.data?.error || error.message))
  }
}

onMounted(() => {
  fetchPost()
})
</script>