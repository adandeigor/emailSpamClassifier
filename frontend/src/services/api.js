import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:5000',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Intercepteur pour gérer les erreurs
api.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export const emailApi = {
  // Prédire si un email est spam
  async predict(email) {
    const response = await api.post('/api/predict', { email })
    return response.data
  },

  // Récupérer les statistiques du modèle
  async getModelStats() {
    const response = await api.get('/api/model/stats')
    return response.data
  },

  // Vérifier la santé de l'API
  async healthCheck() {
    const response = await api.get('/api/health')
    return response.data
  }
}

export default api
