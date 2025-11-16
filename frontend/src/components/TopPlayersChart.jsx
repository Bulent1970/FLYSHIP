import { motion } from 'framer-motion'
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts'

const COLORS = [
  '#8B5CF6', // Primary purple
  '#6366F1', // Indigo
  '#A78BFA', // Light purple
  '#C4B5FD', // Lighter purple
  '#DDD6FE', // Very light purple
  '#EC4899', // Pink
  '#F472B6', // Light pink
  '#10B981', // Green
  '#3B82F6', // Blue
  '#F59E0B', // Orange
]

const TopPlayersChart = ({ title, data, type }) => {
  if (!data || data.length === 0) {
    return (
      <div className="card p-6">
        <h3 className="text-xl font-bold mb-4 gradient-text">{title}</h3>
        <p className="text-gray-400">No data available</p>
      </div>
    )
  }

  // Prepare data for pie chart
  const chartData = data.slice(0, 10).map((item) => ({
    name: item.country,
    value: item.value_usd || 0,
    share: item.market_share_percentage || 0,
  }))

  const formatCurrency = (value) => {
    if (value >= 1000000000) {
      return `$${(value / 1000000000).toFixed(2)}B`
    } else if (value >= 1000000) {
      return `$${(value / 1000000).toFixed(2)}M`
    } else {
      return `$${value.toLocaleString()}`
    }
  }

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-dark-800 border border-primary-600 rounded-lg p-3">
          <p className="font-semibold">{payload[0].name}</p>
          <p className="text-sm text-primary-400">
            {formatCurrency(payload[0].value)}
          </p>
          {payload[0].payload.share > 0 && (
            <p className="text-xs text-gray-400">
              {payload[0].payload.share.toFixed(1)}% of market
            </p>
          )}
        </div>
      )
    }
    return null
  }

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h3 className="text-xl font-bold mb-4 gradient-text">{title}</h3>

      {/* Pie Chart */}
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={chartData}
              cx="50%"
              cy="50%"
              labelLine={false}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
            >
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Pie>
            <Tooltip content={<CustomTooltip />} />
          </PieChart>
        </ResponsiveContainer>
      </div>

      {/* Legend / Table */}
      <div className="mt-6 space-y-2">
        {data.slice(0, 5).map((item, index) => (
          <div
            key={index}
            className="flex items-center justify-between p-2 bg-dark-800/50 rounded hover:bg-dark-700/50 transition-colors"
          >
            <div className="flex items-center space-x-3">
              <div
                className="w-3 h-3 rounded-full"
                style={{ backgroundColor: COLORS[index % COLORS.length] }}
              />
              <span className="font-medium">{item.country}</span>
            </div>
            <div className="text-right">
              <p className="font-semibold text-primary-400">
                {formatCurrency(item.value_usd)}
              </p>
              {item.market_share_percentage && (
                <p className="text-xs text-gray-400">
                  {item.market_share_percentage.toFixed(1)}%
                </p>
              )}
            </div>
          </div>
        ))}
      </div>
    </motion.div>
  )
}

export default TopPlayersChart
