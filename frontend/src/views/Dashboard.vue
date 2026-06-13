<template>
  <div class="dashboard">
    <h1>Dashboard</h1>
    <div class="grid">
      <div class="card">
        <h3>Market Overview</h3>
        <p>Shanghai Composite Index: 3,200.00 (+1.2%)</p>
      </div>
      <div class="card">
        <h3>Your Portfolio</h3>
        <p>Total Value: ¥100,000</p>
      </div>
      <div class="card">
        <h3>Today's Gainers</h3>
        <ul>
          <li>Stock A: +5.2%</li>
          <li>Stock B: +4.1%</li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup>
// Dashboard component
</script>

<style scoped>
.dashboard {
  display: grid;
  gap: 2rem;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.card {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
</style>
