import { motion } from 'framer-motion'
import { Globe, Users, DollarSign, Package } from 'lucide-react'

const MarketOverview = ({ analysis }) => {
  const formatCurrency = (value) => {
    if (value >= 1000000000) {
      return `$${(value / 1000000000).toFixed(2)}B`
    } else if (value >= 1000000) {
      return `$${(value / 1000000).toFixed(2)}M`
    } else {
      return `$${value.toLocaleString()}`
    }
  }

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h2 className="text-2xl font-bold mb-6 gradient-text">Market Overview</h2>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {/* Market Size */}
        <div className="bg-dark-800/50 rounded-lg p-4">
          <div className="flex items-center space-x-3 mb-3">
            <div className="bg-primary-600/20 p-2 rounded-lg">
              <DollarSign className="w-6 h-6 text-primary-400" />
            </div>
            <div>
              <p className="text-sm text-gray-400">Market Size</p>
              <p className="text-2xl font-bold">
                {formatCurrency(analysis.market_size_usd)}
              </p>
            </div>
          </div>
          <p className="text-xs text-gray-500">Year: {analysis.market_size_year}</p>
        </div>

        {/* Usage Areas */}
        <div className="bg-dark-800/50 rounded-lg p-4">
          <div className="flex items-center space-x-3 mb-3">
            <div className="bg-primary-600/20 p-2 rounded-lg">
              <Package className="w-6 h-6 text-primary-400" />
            </div>
            <div>
              <p className="text-sm text-gray-400">Usage Areas</p>
              <p className="text-2xl font-bold">{analysis.usage_areas?.length || 0}</p>
            </div>
          </div>
          <p className="text-xs text-gray-500">Industries identified</p>
        </div>

        {/* Top Producers */}
        <div className="bg-dark-800/50 rounded-lg p-4">
          <div className="flex items-center space-x-3 mb-3">
            <div className="bg-primary-600/20 p-2 rounded-lg">
              <Globe className="w-6 h-6 text-primary-400" />
            </div>
            <div>
              <p className="text-sm text-gray-400">Producers</p>
              <p className="text-2xl font-bold">{analysis.top_producers?.length || 0}</p>
            </div>
          </div>
          <p className="text-xs text-gray-500">Countries tracked</p>
        </div>

        {/* Major Players */}
        <div className="bg-dark-800/50 rounded-lg p-4">
          <div className="flex items-center space-x-3 mb-3">
            <div className="bg-primary-600/20 p-2 rounded-lg">
              <Users className="w-6 h-6 text-primary-400" />
            </div>
            <div>
              <p className="text-sm text-gray-400">Major Players</p>
              <p className="text-2xl font-bold">{analysis.major_players?.length || 0}</p>
            </div>
          </div>
          <p className="text-xs text-gray-500">Companies identified</p>
        </div>
      </div>

      {/* HS Code Details */}
      {analysis.hs_code_info && (
        <div className="mt-6 bg-dark-800/50 rounded-lg p-4">
          <h3 className="font-semibold mb-2">HS Code Details</h3>
          <p className="text-sm text-gray-400 mb-1">
            {analysis.hs_code_info.description}
          </p>
          <div className="flex space-x-4 text-xs text-gray-500 mt-2">
            <span>Chapter: {analysis.hs_code_info.chapter}</span>
            <span>Heading: {analysis.hs_code_info.heading}</span>
          </div>
        </div>
      )}
    </motion.div>
  )
}

export default MarketOverview
