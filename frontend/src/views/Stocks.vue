<template>
  <div class="stocks-page">
    <h1>Stocks</h1>
    <div class="search-bar">
      <input v-model="searchQuery" type="text" placeholder="Search stock code or name..." @input="handleSearch" />
    </div>
    <div class="stocks-grid">
      <div v-for="stock in stocks" :key="stock.code" class="stock-card">
        <router-link :to="`/stock/${stock.code}`" class="stock-link">
          <h3>{{ stock.code }} - {{ stock.name }}</h3>
          <p>{{ stock.sector }} / {{ stock.industry }}</p>
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useStockStore } from '../stores/stocks'

const stockStore = useStockStore()
const searchQuery = ref('')
const stocks = ref([])

onMounted(() => {
  fetchStocks()
})

const fetchStocks = async () => {
  await stockStore.getStockList()
  stocks.value = stockStore.stocks
}

const handleSearch = async () => {
  if (searchQuery.value.length >= 2) {
    await stockStore.searchStocks(searchQuery.value)
  } else {
    await fetchStocks()
  }
  stocks.value = stockStore.stocks
}
</script>

<style scoped>
.stocks-page {
  display: grid;
  gap: 2rem;
}

.search-bar {
  display: flex;
  gap: 1rem;
}

.search-bar input {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
}

.stocks-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1rem;
}

.stock-card {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: transform 0.2s, box-shadow 0.2s;
}

.stock-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.stock-link {
  display: block;
  padding: 1.5rem;
  text-decoration: none;
  color: inherit;
}

.stock-link h3 {
  margin: 0 0 0.5rem 0;
  font-size: 1.1rem;
}

.stock-link p {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
}
</style>
