import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('auth_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized
      localStorage.removeItem('auth_token')
    }
    return Promise.reject(error)
  }
)

// API Methods
export const analyzeProduct = async (productData) => {
  try {
    const response = await api.post('/api/v1/analyze', productData)
    return response.data
  } catch (error) {
    console.error('Error analyzing product:', error)
    throw error
  }
}

export const refineAnalysis = async (analysisId, userAnswers) => {
  try {
    const response = await api.post('/api/v1/refine', {
      analysis_id: analysisId,
      user_answers: userAnswers,
    })
    return response.data
  } catch (error) {
    console.error('Error refining analysis:', error)
    throw error
  }
}

export const generateReport = async (analysisId, format = 'pdf', language = 'en') => {
  try {
    const response = await api.post('/api/v1/report', {
      analysis_id: analysisId,
      format,
      language,
      include_charts: true,
    })
    return response.data
  } catch (error) {
    console.error('Error generating report:', error)
    throw error
  }
}

export const searchHSCode = async (query) => {
  try {
    const response = await api.get('/api/v1/search-hs-code', {
      params: { query },
    })
    return response.data
  } catch (error) {
    console.error('Error searching HS code:', error)
    throw error
  }
}

export const checkHealth = async () => {
  try {
    const response = await api.get('/health')
    return response.data
  } catch (error) {
    console.error('Health check failed:', error)
    throw error
  }
}

export default api
