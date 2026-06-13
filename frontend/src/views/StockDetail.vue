<template>
  <div class="stock-detail">
    <h1>{{ stockCode }}</h1>
    <div class="chart-container">
      <div ref="chartContainer" id="chart"></div>
    </div>
    <div class="analysis-panel">
      <div class="indicators">
        <h3>Technical Indicators</h3>
        <div v-for="(value, key) in indicators" :key="key" class="indicator-item">
          <span class="label">{{ key }}:</span>
          <span class="value">{{ formatValue(value) }}</span>
        </div>
      </div>
      <div class="signals">
        <h3>Trading Signals</h3>
        <div class="signal-item">
          <span class="signal-type">{{ signals?.overall?.signal || 'HOLD' }}</span>
          <span class="confidence">Confidence: {{ (signals?.overall?.confidence * 100).toFixed(1) }}%</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useStockStore } from '../stores/stocks'
import * as echarts from 'echarts'

const route = useRoute()
const stockStore = useStockStore()

const stockCode = ref(route.params.code)
const indicators = ref({})
const signals = ref({})
const klineData = ref([])
const chartContainer = ref(null)

onMounted(async () => {
  await loadData()
  initChart()
})

const loadData = async () => {
  klineData.value = await stockStore.getKlineData(stockCode.value)
  indicators.value = await stockStore.getIndicators(stockCode.value)
  signals.value = await stockStore.getSignals(stockCode.value)
}

const initChart = () => {
  if (!chartContainer.value) return

  const chart = echarts.init(chartContainer.value)

  const option = {
    title: { text: `${stockCode.value} K-Line Chart` },
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: klineData.value.map((d) => d.date),
    },
    yAxis: { type: 'value' },
    series: [
      {
        name: 'Close',
        data: klineData.value.map((d) => d.close),
        type: 'line',
      },
    ],
  }

  chart.setOption(option)

  window.addEventListener('resize', () => chart.resize())
}

const formatValue = (value) => {
  if (typeof value === 'number') {
    return value.toFixed(2)
  }
  if (typeof value === 'object') {
    return JSON.stringify(value)
  }
  return value
}
</script>

<style scoped>
.stock-detail {
  display: grid;
  gap: 2rem;
}

.chart-container {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  height: 400px;
}

#chart {
  width: 100%;
  height: 100%;
}

.analysis-panel {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
}

.indicators,
.signals {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.indicator-item {
  display: flex;
  justify-content: space-between;
  padding: 0.5rem 0;
  border-bottom: 1px solid #eee;
}

.label {
  font-weight: 500;
}

.value {
  color: #667eea;
}

.signal-type {
  font-size: 1.5rem;
  font-weight: bold;
  color: #667eea;
}

.confidence {
  display: block;
  margin-top: 0.5rem;
  color: #666;
}
</style>
