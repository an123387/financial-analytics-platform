<template>
  <div id="app" class="app-container">
    <header class="app-header">
      <div class="logo">
        <h1>📈 Financial Analytics Platform</h1>
      </div>
      <nav class="nav-menu">
        <router-link to="/" class="nav-item">Dashboard</router-link>
        <router-link to="/stocks" class="nav-item">Stocks</router-link>
        <router-link to="/portfolio" class="nav-item">Portfolio</router-link>
        <router-link to="/alerts" class="nav-item">Alerts</router-link>
        <router-link to="/settings" class="nav-item">Settings</router-link>
      </nav>
    </header>

    <main class="app-main">
      <router-view />
    </main>

    <footer class="app-footer">
      <p>&copy; 2024 Financial Analytics Platform. All rights reserved.</p>
    </footer>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useStockStore } from './stores/stocks'

const stockStore = useStockStore()

onMounted(() => {
  // Initialize data on app load
  console.log('App mounted')
})
</script>

<style scoped>
.app-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background-color: #f5f7fa;
}

.app-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.logo h1 {
  margin: 0;
  font-size: 1.5rem;
}

.nav-menu {
  display: flex;
  gap: 2rem;
}

.nav-item {
  color: white;
  text-decoration: none;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  transition: background-color 0.3s;
}

.nav-item:hover,
.nav-item.router-link-active {
  background-color: rgba(255, 255, 255, 0.2);
}

.app-main {
  flex: 1;
  overflow-y: auto;
  padding: 2rem;
}

.app-footer {
  background-color: #2c3e50;
  color: white;
  text-align: center;
  padding: 1rem;
  border-top: 1px solid #34495e;
}
</style>
