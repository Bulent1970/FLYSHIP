import { useState } from 'react'
import { motion } from 'framer-motion'
import ProductSearch from './components/ProductSearch'
import AnalysisDashboard from './components/AnalysisDashboard'
import Header from './components/Header'

function App() {
  const [analysisData, setAnalysisData] = useState(null)
  const [isLoading, setIsLoading] = useState(false)

  const handleAnalysisComplete = (data) => {
    setAnalysisData(data)
  }

  return (
    <div className="min-h-screen bg-dark-900">
      <Header />

      <main className="container mx-auto px-4 py-8">
        {!analysisData ? (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <ProductSearch
              onAnalysisComplete={handleAnalysisComplete}
              isLoading={isLoading}
              setIsLoading={setIsLoading}
            />
          </motion.div>
        ) : (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.5 }}
          >
            <AnalysisDashboard
              data={analysisData}
              onNewSearch={() => setAnalysisData(null)}
            />
          </motion.div>
        )}
      </main>

      {/* Footer */}
      <footer className="mt-20 py-8 border-t border-dark-700">
        <div className="container mx-auto px-4 text-center text-gray-400">
          <p>&copy; 2024 FLYSHIP - B2B Market Intelligence Platform</p>
          <p className="text-sm mt-2">
            Powered by AI-driven market analysis
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
