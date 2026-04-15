<!-- src/views/Home.vue -->
<template>
  <div>
    <div class="row mb-4">
      <div class="col-md-6">
        <input 
          type="text" 
          class="form-control" 
          v-model="searchQuery" 
          placeholder="搜索文章..."
          @input="handleSearch"
        />
      </div>
      <div class="col-md-6 text-end">
        <span class="text-muted">共 {{ totalCount }} 篇文章</span>
      </div>
    </div>
    
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">加载中...</span>
      </div>
    </div>
    
    <div v-else>
      <div v-for="post in posts" :key="post.id" class="card mb-4">
        <div class="card-body">
          <h2 class="card-title">
            <router-link :to="`/post/${post.id}`" class="text-decoration-none">
              {{ post.title }}
            </router-link>
          </h2>
          <p class="text-muted">
            作者：{{ post.author?.username }} | 
            发布时间：{{ formatDate(post.published_date) }}
          </p>
          <p class="card-text">{{ truncate(post.content, 150) }}</p>
          
          <router-link :to="`/post/${post.id}`" class="btn btn-primary btn-sm">
            阅读更多
          </router-link>
        </div>
      </div>
      
      <div v-if="posts.length === 0" class="text-center py-5">
        <p class="text-muted">暂无文章</p>
      </div>
      
      <!-- 分页 -->
      <nav v-if="totalPages > 1" class="mt-4">
        <ul class="pagination justify-content-center">
          <li class="page-item" :class="{ disabled: currentPage === 1 }">
            <button class="page-link" @click="changePage(currentPage - 1)">上一页</button>
          </li>
          <li v-for="page in totalPages" :key="page" 
              class="page-item" :class="{ active: page === currentPage }">
            <button class="page-link" @click="changePage(page)">{{ page }}</button>
          </li>
          <li class="page-item" :class="{ disabled: currentPage === totalPages }">
            <button class="page-link" @click="changePage(currentPage + 1)">下一页</button>
          </li>
        </ul>
      </nav>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { postAPI } from '../api'

const posts = ref([])
const loading = ref(false)
const searchQuery = ref('')
const currentPage = ref(1)
const totalPages = ref(1)
const totalCount = ref(0)

let searchTimeout = null

const fetchPosts = async () => {
  loading.value = true
  try {
    const response = await postAPI.getPosts({
      page: currentPage.value,
      search: searchQuery.value
    })
    posts.value = response.data.results || response.data
    totalCount.value = response.data.count || posts.value.length
    totalPages.value = Math.ceil(totalCount.value / 10)
  } catch (error) {
    console.error('获取文章失败:', error)
    alert('获取文章失败，请检查后端服务是否启动')
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    currentPage.value = 1
    fetchPosts()
  }, 300)
}

const changePage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
    fetchPosts()
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return '未发布'
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

const truncate = (text, length) => {
  if (!text) return ''
  if (text.length <= length) return text
  return text.substring(0, length) + '...'
}

onMounted(() => {
  fetchPosts()
})
</script>