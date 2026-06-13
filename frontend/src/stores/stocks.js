import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../services/api'

export const useStockStore = defineStore('stocks', () => {
  const stocks = ref([])
  const selectedStock = ref(null)
  const loading = ref(false)
  const error = ref(null)

  const getStockList = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/stocks/list')
      stocks.value = response.data.data
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  const searchStocks = async (query) => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/stocks/search', {
        params: { q: query },
      })
      stocks.value = response.data.data
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  const getStockQuote = async (code) => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/stocks/quote/${code}`)
      selectedStock.value = response.data.data
      return response.data.data
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  const getKlineData = async (code, params = {}) => {
    try {
      const response = await api.get(`/stocks/kline/${code}`, { params })
      return response.data.data
    } catch (err) {
      error.value = err.message
      return []
    }
  }

  const getIndicators = async (code) => {
    try {
      const response = await api.get(`/analysis/indicators/${code}`)
      return response.data.indicators
    } catch (err) {
      error.value = err.message
      return {}
    }
  }

  const getSignals = async (code) => {
    try {
      const response = await api.get(`/analysis/signals/${code}`)
      return response.data.signals
    } catch (err) {
      error.value = err.message
      return {}
    }
  }

  return {
    stocks,
    selectedStock,
    loading,
    error,
    getStockList,
    searchStocks,
    getStockQuote,
    getKlineData,
    getIndicators,
    getSignals,
  }
})
