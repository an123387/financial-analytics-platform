import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../services/api'

export const usePortfolioStore = defineStore('portfolio', () => {
  const portfolios = ref([])
  const currentPortfolio = ref(null)
  const loading = ref(false)
  const error = ref(null)

  const getPortfolios = async (userId = 1) => {
    loading.value = true
    error.value = null
    try {
      // Implementation would fetch user portfolios
      portfolios.value = []
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  const getPortfolio = async (portfolioId) => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/portfolio/${portfolioId}`)
      currentPortfolio.value = response.data.data
      return response.data.data
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  const createPortfolio = async (name, description = '') => {
    try {
      const response = await api.post('/portfolio', {
        user_id: 1,
        name,
        description,
      })
      return response.data.data
    } catch (err) {
      error.value = err.message
    }
  }

  const addPosition = async (portfolioId, positionData) => {
    try {
      const response = await api.post(`/portfolio/${portfolioId}/position`, positionData)
      return response.data.data
    } catch (err) {
      error.value = err.message
    }
  }

  return {
    portfolios,
    currentPortfolio,
    loading,
    error,
    getPortfolios,
    getPortfolio,
    createPortfolio,
    addPosition,
  }
})
