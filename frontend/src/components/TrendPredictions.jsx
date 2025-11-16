import { motion } from 'framer-motion'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts'
import { TrendingUp, TrendingDown, Minus } from 'lucide-react'

const TrendPredictions = ({ predictions }) => {
  if (!predictions || predictions.length === 0) {
    return null
  }

  const getTrendIcon = (trend) => {
    if (trend.toLowerCase().includes('increas') || trend.toLowerCase().includes('growth')) {
      return <TrendingUp className="w-5 h-5 text-green-400" />
    } else if (
      trend.toLowerCase().includes('decreas') ||
      trend.toLowerCase().includes('decline')
    ) {
      return <TrendingDown className="w-5 h-5 text-red-400" />
    }
    return <Minus className="w-5 h-5 text-gray-400" />
  }

  const getTrendColor = (trend) => {
    if (trend.toLowerCase().includes('increas') || trend.toLowerCase().includes('growth')) {
      return 'text-green-400'
    } else if (
      trend.toLowerCase().includes('decreas') ||
      trend.toLowerCase().includes('decline')
    ) {
      return 'text-red-400'
    }
    return 'text-gray-400'
  }

  // Prepare data for line chart
  const chartData = predictions.map((pred, index) => ({
    year: pred.year,
    confidence: pred.confidence_level * 100,
  }))

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h2 className="text-2xl font-bold mb-6 gradient-text">
        Market Trends & Predictions (2025-2030)
      </h2>

      {/* Confidence Chart */}
      <div className="mb-8 h-64">
        <h3 className="text-sm text-gray-400 mb-4">Prediction Confidence Levels</h3>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="year" stroke="#94A3B8" />
            <YAxis stroke="#94A3B8" domain={[0, 100]} />
            <Tooltip
              contentStyle={{
                backgroundColor: '#1E293B',
                border: '1px solid #6366F1',
                borderRadius: '8px',
              }}
            />
            <Legend />
            <Line
              type="monotone"
              dataKey="confidence"
              stroke="#8B5CF6"
              strokeWidth={3}
              dot={{ fill: '#8B5CF6', r: 5 }}
              activeDot={{ r: 8 }}
              name="Confidence %"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Predictions Timeline */}
      <div className="space-y-4">
        {predictions.map((prediction, index) => (
          <motion.div
            key={index}
            className="bg-dark-800/50 rounded-lg p-4 card-hover"
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <div className="flex items-start justify-between mb-3">
              <div className="flex items-center space-x-3">
                <span className="text-2xl font-bold text-primary-400">
                  {prediction.year}
                </span>
                <div className="h-8 w-px bg-dark-700" />
                <div className="flex items-center space-x-2">
                  {getTrendIcon(prediction.predicted_price_trend)}
                  <span className={`font-semibold ${getTrendColor(prediction.predicted_price_trend)}`}>
                    {prediction.predicted_price_trend}
                  </span>
                </div>
              </div>
              <div className="text-right">
                <p className="text-xs text-gray-400">Confidence</p>
                <p className="text-lg font-bold text-primary-400">
                  {(prediction.confidence_level * 100).toFixed(0)}%
                </p>
              </div>
            </div>

            <div className="mb-3">
              <span className="text-sm text-gray-400">Demand: </span>
              <span className={`text-sm font-semibold ${getTrendColor(prediction.predicted_demand_change)}`}>
                {prediction.predicted_demand_change}
              </span>
            </div>

            {/* Key Factors */}
            {prediction.key_factors && prediction.key_factors.length > 0 && (
              <div>
                <p className="text-xs text-gray-400 mb-2">Key Factors:</p>
                <div className="flex flex-wrap gap-2">
                  {prediction.key_factors.map((factor, i) => (
                    <span
                      key={i}
                      className="text-xs bg-primary-900/30 text-primary-300 px-3 py-1 rounded-full"
                    >
                      {factor}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </motion.div>
        ))}
      </div>
    </motion.div>
  )
}

export default TrendPredictions
