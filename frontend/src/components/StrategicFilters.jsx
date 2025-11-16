import { motion } from 'framer-motion'
import {
  DollarSign,
  ShieldAlert,
  Lock,
  Users,
  TrendingUp,
  AlertTriangle,
  CheckCircle,
} from 'lucide-react'

const StrategicFilters = ({ filtering }) => {
  const {
    profitability,
    entry_barriers,
    government_intervention,
    market_consolidation,
    overall_attractiveness_score,
  } = filtering

  // Helper function to get color based on value
  const getProfitabilityColor = (rating) => {
    if (rating === 'High') return 'text-green-400 border-green-500'
    if (rating === 'Medium') return 'text-yellow-400 border-yellow-500'
    return 'text-red-400 border-red-500'
  }

  const getBarrierColor = (level) => {
    if (level === 'low') return 'text-green-400 border-green-500'
    if (level === 'medium') return 'text-yellow-400 border-yellow-500'
    return 'text-red-400 border-red-500'
  }

  const getRiskColor = (risk) => {
    if (risk === 'low') return 'text-green-400 border-green-500'
    if (risk === 'medium') return 'text-yellow-400 border-yellow-500'
    return 'text-red-400 border-red-500'
  }

  const getAttractivenessColor = (score) => {
    if (score >= 7) return 'text-green-400'
    if (score >= 4) return 'text-yellow-400'
    return 'text-red-400'
  }

  return (
    <motion.div
      className="space-y-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      {/* Overall Attractiveness Score */}
      <div className="card p-6 border-2 border-primary-600">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-xl font-bold text-gray-300 mb-2">
              Overall Market Attractiveness
            </h2>
            <p className="text-sm text-gray-400">
              Comprehensive score based on all strategic factors
            </p>
          </div>
          <div className="text-center">
            <div
              className={`text-6xl font-bold ${getAttractivenessColor(
                overall_attractiveness_score
              )}`}
            >
              {overall_attractiveness_score.toFixed(1)}
            </div>
            <div className="text-sm text-gray-400">out of 10</div>
          </div>
        </div>
      </div>

      {/* Filter Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {/* Profitability Card */}
        <motion.div
          className={`card p-6 border-2 ${getProfitabilityColor(
            profitability.profitability_rating
          )}`}
          whileHover={{ scale: 1.02 }}
        >
          <div className="flex items-center justify-between mb-4">
            <DollarSign className="w-8 h-8 text-primary-500" />
            {profitability.profitability_rating === 'High' ? (
              <CheckCircle className="w-6 h-6 text-green-400" />
            ) : profitability.profitability_rating === 'Medium' ? (
              <AlertTriangle className="w-6 h-6 text-yellow-400" />
            ) : (
              <AlertTriangle className="w-6 h-6 text-red-400" />
            )}
          </div>
          <h3 className="text-lg font-semibold mb-2">Profitability</h3>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Rating:</span>
              <span className="font-bold">{profitability.profitability_rating}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Avg Margin:</span>
              <span className="font-bold">{profitability.average_margin_percentage}%</span>
            </div>
            {profitability.ebitda_percentage && (
              <div className="flex justify-between text-sm">
                <span className="text-gray-400">EBITDA:</span>
                <span className="font-bold">{profitability.ebitda_percentage}%</span>
              </div>
            )}
          </div>
        </motion.div>

        {/* Entry Barriers Card */}
        <motion.div
          className={`card p-6 border-2 ${getBarrierColor(entry_barriers.barrier_level)}`}
          whileHover={{ scale: 1.02 }}
        >
          <div className="flex items-center justify-between mb-4">
            <Lock className="w-8 h-8 text-primary-500" />
            {entry_barriers.barrier_level === 'low' ? (
              <CheckCircle className="w-6 h-6 text-green-400" />
            ) : entry_barriers.barrier_level === 'medium' ? (
              <AlertTriangle className="w-6 h-6 text-yellow-400" />
            ) : (
              <AlertTriangle className="w-6 h-6 text-red-400" />
            )}
          </div>
          <h3 className="text-lg font-semibold mb-2">Entry Barriers</h3>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Level:</span>
              <span className="font-bold uppercase">{entry_barriers.barrier_level}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Score:</span>
              <span className="font-bold">{entry_barriers.barrier_score}/10</span>
            </div>
            <div className="text-xs text-gray-500 mt-2">
              {entry_barriers.capital_requirements}
            </div>
          </div>
        </motion.div>

        {/* Government Intervention Card */}
        <motion.div
          className={`card p-6 border-2 ${getRiskColor(
            government_intervention.risk_score
          )}`}
          whileHover={{ scale: 1.02 }}
        >
          <div className="flex items-center justify-between mb-4">
            <ShieldAlert className="w-8 h-8 text-primary-500" />
            {government_intervention.risk_score === 'low' ? (
              <CheckCircle className="w-6 h-6 text-green-400" />
            ) : government_intervention.risk_score === 'medium' ? (
              <AlertTriangle className="w-6 h-6 text-yellow-400" />
            ) : (
              <AlertTriangle className="w-6 h-6 text-red-400" />
            )}
          </div>
          <h3 className="text-lg font-semibold mb-2">Govt. Risk</h3>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Risk Level:</span>
              <span className="font-bold uppercase">{government_intervention.risk_score}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Strategic:</span>
              <span className="font-bold">
                {government_intervention.strategic_product_status ? 'Yes' : 'No'}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Oligopoly:</span>
              <span className="font-bold">
                {government_intervention.oligopoly_status ? 'Yes' : 'No'}
              </span>
            </div>
          </div>
        </motion.div>

        {/* Market Consolidation Card */}
        <motion.div
          className="card p-6 border-2 border-primary-600"
          whileHover={{ scale: 1.02 }}
        >
          <div className="flex items-center justify-between mb-4">
            <Users className="w-8 h-8 text-primary-500" />
            <TrendingUp className="w-6 h-6 text-primary-400" />
          </div>
          <h3 className="text-lg font-semibold mb-2">Market Structure</h3>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Type:</span>
              <span className="font-bold uppercase">
                {market_consolidation.market_structure}
              </span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Top 5 Share:</span>
              <span className="font-bold">{market_consolidation.top5_market_share}%</span>
            </div>
            <div className="flex justify-between text-sm">
              <span className="text-gray-400">Players:</span>
              <span className="font-bold">
                {market_consolidation.number_of_major_players}
              </span>
            </div>
          </div>
        </motion.div>
      </div>
    </motion.div>
  )
}

export default StrategicFilters
