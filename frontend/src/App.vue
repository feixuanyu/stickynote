<script setup>
import { ref, onMounted } from 'vue'

// --- 1. 逻辑部分 (JS) ---
const words = ref([])
const loading = ref(true)
const error = ref(null)

const fetchWords = async () => {
  try {
    const res = await fetch('http://127.0.0.1:8000/api/test')
    if (!res.ok) throw new Error('后端连接失败')
    const json = await res.json()
    words.value = json.data
  } catch (err) {
    error.value = "无法连接后端，请检查 main.py 是否运行"
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchWords()
})
</script>

<template>
  <!-- --- 2. 结构部分 (HTML) --- -->
  <div class="app-container">
    <header>
      <h1 class="logo">StickyNote<span class="dot">.</span></h1>
      <p class="subtitle">我的后端单词本 (Vue SFC版)</p>
    </header>

    <!-- 加载中 -->
    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>正在读取数据...</p>
    </div>

    <!-- 错误信息 -->
    <div v-else-if="error" class="error-box">
      <p>{{ error }}</p>
    </div>

    <!-- 数据列表 -->
    <div v-else class="card-list">
      <div v-for="(item, index) in words" :key="index" class="card">
        <div class="card-header">
          <span class="card-badge">#{{ index + 1 }}</span>
        </div>
        <h2 class="card-word">{{ item.word }}</h2>
        <p class="card-meaning">{{ item.meaning }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* --- 3. 样式部分 (CSS) --- */
/* scoped 保证了这里的样式只属于当前组件，不污染全局 */

.app-container {
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 20px;
  font-family: system-ui, -apple-system, sans-serif;
  color: #2c3e50;
}

header {
  text-align: center;
  margin-bottom: 60px;
}

.logo {
  font-size: 3.5rem;
  font-weight: 800;
  letter-spacing: -2px;
  margin: 0;
  background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.dot {
  color: #42b883;
  -webkit-text-fill-color: #42b883;
}

.subtitle {
  color: #94a3b8;
  font-size: 1.1rem;
  margin-top: 10px;
  font-weight: 500;
}

.card-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 30px;
}

.card {
  background: white;
  border-radius: 24px;
  padding: 32px;
  box-shadow: 0 10px 40px -10px rgba(0,0,0,0.05);
  border: 1px solid #f1f5f9;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  flex-direction: column;
}

.card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px -10px rgba(0,0,0,0.1);
  border-color: #e2e8f0;
}

.card-header {
  margin-bottom: 20px;
}

.card-badge {
  background: #ecfdf5;
  color: #059669;
  padding: 6px 12px;
  border-radius: 99px;
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.5px;
}

.card-word {
  font-size: 2rem;
  font-weight: 800;
  color: #1e293b;
  margin: 0 0 12px 0;
  letter-spacing: -0.5px;
}

.card-meaning {
  font-size: 1.15rem;
  color: #64748b;
  margin: 0;
  line-height: 1.6;
}

/* 加载动画小圆圈 */
.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #e2e8f0;
  border-top-color: #42b883;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 20px;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.loading {
  text-align: center;
  padding: 60px;
  color: #94a3b8;
}

.error-box {
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: #ef4444;
  padding: 24px;
  border-radius: 16px;
  text-align: center;
  font-weight: 500;
}
</style>
