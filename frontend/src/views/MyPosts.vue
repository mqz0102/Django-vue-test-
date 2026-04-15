<!-- src/views/MyPosts.vue -->
<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h1>我的文章</h1>
      <router-link to="/create" class="btn btn-success">新建文章</router-link>
    </div>
    
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary"></div>
    </div>
    
    <div v-else>
      <div v-for="post in posts" :key="post.id" class="card mb-3">
        <div class="card-body">
          <div class="d-flex justify-content-between align-items-start">
            <div>
              <h5 class="card-title">
                <router-link :to="`/post/${post.id}`">
                  {{ post.title }}
                </router-link>
              </h5>
              <p class="text-muted small">
                创建时间：{{ formatDate(post.created_date) }}
                <span v-if="post.published_date" class="text-success">
                  · 已发布
                </span>
                <span v-else class="text-warning">
                  · 草稿
                </span>
              </p>
            </div>
            <div class="btn-group">
              <button class="btn btn-sm btn-warning" @click="publishPost(post.id)" v-if="!post.published_date">
                发布
              </button>
              <button class="btn btn-sm btn-danger" @click="deletePost(post.id)">
                删除
              </button>
            </div>
          </div>
        </div>
      </div>
      
      <div v-if="posts.length === 0" class="text-center py-5">
        <p class="text-muted">还没有文章，点击"新建文章"开始创作吧！</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { postAPI } from '../api'

const posts = ref([])
const loading = ref(true)

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

const fetchMyPosts = async () => {
  loading.value = true
  try {
    const response = await postAPI.getMyPosts()
    posts.value = response.data.results || response.data
  } catch (error) {
    console.error('获取文章失败:', error)
  } finally {
    loading.value = false
  }
}

const publishPost = async (id) => {
  try {
    await postAPI.publishPost(id)
    fetchMyPosts()
  } catch (error) {
    alert('发布失败：' + error.message)
  }
}

const deletePost = async (id) => {
  if (!confirm('确定要删除这篇文章吗？')) return
  
  try {
    await postAPI.deletePost(id)
    fetchMyPosts()
  } catch (error) {
    alert('删除失败：' + error.message)
  }
}

onMounted(() => {
  fetchMyPosts()
})
</script>