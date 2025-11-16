import { useState } from 'react'
import { motion } from 'framer-motion'
import { Search, Sparkles, AlertCircle } from 'lucide-react'
import { analyzeProduct } from '../services/api'

const ProductSearch = ({ onAnalysisComplete, isLoading, setIsLoading }) => {
  const [productName, setProductName] = useState('')
  const [hsCode, setHsCode] = useState('')
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!productName.trim()) {
      setError('Please enter a product name')
      return
    }

    setIsLoading(true)
    setError(null)

    try {
      const result = await analyzeProduct({
        product_name: productName,
        hs_code: hsCode || null,
      })

      onAnalysisComplete(result)
    } catch (err) {
      console.error('Analysis error:', err)
      setError(err.response?.data?.detail || 'Failed to analyze product. Please try again.')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto mt-20">
      {/* Hero Section */}
      <motion.div
        className="text-center mb-12"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <h2 className="text-5xl font-bold mb-4">
          <span className="gradient-text">Discover Market Intelligence</span>
        </h2>
        <p className="text-xl text-gray-400">
          Comprehensive B2B product analysis powered by AI
        </p>
      </motion.div>

      {/* Search Card */}
      <motion.div
        className="card p-8"
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5, delay: 0.2 }}
      >
        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Product Name Input */}
          <div>
            <label htmlFor="productName" className="block text-sm font-medium text-gray-300 mb-2">
              Product Name or Description
            </label>
            <div className="relative">
              <input
                id="productName"
                type="text"
                value={productName}
                onChange={(e) => setProductName(e.target.value)}
                placeholder="e.g., ASTM A500 structural steel pipe, Lithium-ion batteries, etc."
                className="input-field w-full pl-12"
                disabled={isLoading}
              />
              <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-500" />
            </div>
          </div>

          {/* HS Code Input (Optional) */}
          <div>
            <label htmlFor="hsCode" className="block text-sm font-medium text-gray-300 mb-2">
              HS Code <span className="text-gray-500">(Optional)</span>
            </label>
            <input
              id="hsCode"
              type="text"
              value={hsCode}
              onChange={(e) => setHsCode(e.target.value)}
              placeholder="e.g., 730661"
              className="input-field w-full"
              disabled={isLoading}
            />
            <p className="text-xs text-gray-500 mt-1">
              Leave empty to auto-detect HS code
            </p>
          </div>

          {/* Error Message */}
          {error && (
            <motion.div
              className="bg-red-900/20 border border-red-500 rounded-lg p-4 flex items-start space-x-3"
              initial={{ opacity: 0, y: -10 }}
              animate={{ opacity: 1, y: 0 }}
            >
              <AlertCircle className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" />
              <p className="text-sm text-red-300">{error}</p>
            </motion.div>
          )}

          {/* Submit Button */}
          <motion.button
            type="submit"
            className="btn-primary w-full relative overflow-hidden group"
            disabled={isLoading}
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            {isLoading ? (
              <span className="flex items-center justify-center space-x-2">
                <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                  <circle
                    className="opacity-25"
                    cx="12"
                    cy="12"
                    r="10"
                    stroke="currentColor"
                    strokeWidth="4"
                    fill="none"
                  />
                  <path
                    className="opacity-75"
                    fill="currentColor"
                    d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
                  />
                </svg>
                <span>Analyzing...</span>
              </span>
            ) : (
              <span className="flex items-center justify-center space-x-2">
                <Sparkles className="w-5 h-5" />
                <span>Start Analysis</span>
              </span>
            )}
          </motion.button>
        </form>
      </motion.div>

      {/* Features */}
      <motion.div
        className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6, delay: 0.4 }}
      >
        {[
          {
            title: 'Strategic Filtering',
            description: 'Auto-analysis of profitability, barriers, and risks',
          },
          {
            title: 'Market Intelligence',
            description: 'Top producers, consumers, and price trends',
          },
          {
            title: 'Future Predictions',
            description: '2025-2030 forecasts with confidence levels',
          },
        ].map((feature, index) => (
          <div
            key={index}
            className="card p-6 text-center card-hover"
          >
            <h3 className="text-lg font-semibold text-primary-400 mb-2">
              {feature.title}
            </h3>
            <p className="text-sm text-gray-400">{feature.description}</p>
          </div>
        ))}
      </motion.div>
    </div>
  )
}

export default ProductSearch
