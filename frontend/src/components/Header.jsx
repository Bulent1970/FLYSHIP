import { motion } from 'framer-motion'
import { TrendingUp, Globe, BarChart3 } from 'lucide-react'

const Header = () => {
  return (
    <header className="border-b border-dark-700 bg-dark-800/50 backdrop-blur-lg sticky top-0 z-50">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <motion.div
            className="flex items-center space-x-3"
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
          >
            <div className="bg-gradient-to-br from-primary-600 to-primary-500 p-2 rounded-lg">
              <Globe className="w-8 h-8 text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold gradient-text">FLYSHIP</h1>
              <p className="text-xs text-gray-400">Market Intelligence Platform</p>
            </div>
          </motion.div>

          <motion.div
            className="flex items-center space-x-6"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
          >
            <div className="hidden md:flex items-center space-x-4 text-sm text-gray-400">
              <div className="flex items-center space-x-2">
                <TrendingUp className="w-4 h-4 text-primary-500" />
                <span>Real-time Analysis</span>
              </div>
              <div className="flex items-center space-x-2">
                <BarChart3 className="w-4 h-4 text-primary-500" />
                <span>Strategic Insights</span>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
    </header>
  )
}

export default Header
