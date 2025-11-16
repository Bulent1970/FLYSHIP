import { motion } from 'framer-motion'
import { ArrowLeft, Download, TrendingUp, TrendingDown, AlertTriangle } from 'lucide-react'
import StrategicFilters from './StrategicFilters'
import MarketOverview from './MarketOverview'
import TopPlayersChart from './TopPlayersChart'
import TrendPredictions from './TrendPredictions'
import TacticalQuestions from './TacticalQuestions'

const AnalysisDashboard = ({ data, onNewSearch }) => {
  const { initial_analysis, tactical_questions, requires_user_input } = data

  const handleDownloadReport = (format) => {
    // TODO: Implement report download
    console.log(`Downloading ${format} report...`)
    alert(`${format.toUpperCase()} report download will be implemented`)
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <motion.div
        className="flex items-center justify-between"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <div className="flex items-center space-x-4">
          <button
            onClick={onNewSearch}
            className="p-2 rounded-lg bg-dark-800 hover:bg-dark-700 transition-colors"
          >
            <ArrowLeft className="w-5 h-5" />
          </button>
          <div>
            <h1 className="text-3xl font-bold gradient-text">
              {initial_analysis.product_name}
            </h1>
            <p className="text-sm text-gray-400">
              HS Code: {initial_analysis.hs_code_info?.code || 'N/A'}
            </p>
          </div>
        </div>

        <div className="flex items-center space-x-3">
          <button
            onClick={() => handleDownloadReport('pdf')}
            className="btn-primary flex items-center space-x-2"
          >
            <Download className="w-4 h-4" />
            <span>PDF Report</span>
          </button>
          <button
            onClick={() => handleDownloadReport('excel')}
            className="bg-dark-700 hover:bg-dark-600 text-white font-semibold py-3 px-6 rounded-lg transition-all duration-300"
          >
            Excel
          </button>
        </div>
      </motion.div>

      {/* Strategic Filters - Top Section */}
      <StrategicFilters filtering={initial_analysis.strategic_filtering} />

      {/* Market Overview */}
      <MarketOverview analysis={initial_analysis} />

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Top Producers */}
        <TopPlayersChart
          title="Top Producer Countries"
          data={initial_analysis.top_producers}
          type="producers"
        />

        {/* Top Consumers */}
        <TopPlayersChart
          title="Top Consumer Countries"
          data={initial_analysis.top_consumers}
          type="consumers"
        />
      </div>

      {/* Trend Predictions */}
      <TrendPredictions predictions={initial_analysis.trend_predictions} />

      {/* Major Players */}
      {initial_analysis.major_players && initial_analysis.major_players.length > 0 && (
        <motion.div
          className="card p-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h2 className="text-2xl font-bold mb-6 gradient-text">
            Major Market Players
          </h2>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-dark-700">
                  <th className="text-left py-3 px-4 text-gray-400 font-semibold">Rank</th>
                  <th className="text-left py-3 px-4 text-gray-400 font-semibold">Company</th>
                  <th className="text-left py-3 px-4 text-gray-400 font-semibold">Country</th>
                  <th className="text-left py-3 px-4 text-gray-400 font-semibold">Market Share</th>
                  <th className="text-left py-3 px-4 text-gray-400 font-semibold">Capacity</th>
                </tr>
              </thead>
              <tbody>
                {initial_analysis.major_players.map((player, index) => (
                  <tr
                    key={index}
                    className="border-b border-dark-800 hover:bg-dark-800/50 transition-colors"
                  >
                    <td className="py-3 px-4">
                      <span className="font-bold text-primary-400">#{player.rank}</span>
                    </td>
                    <td className="py-3 px-4 font-semibold">{player.company_name}</td>
                    <td className="py-3 px-4 text-gray-400">{player.country}</td>
                    <td className="py-3 px-4">
                      {player.market_share_percentage
                        ? `${player.market_share_percentage.toFixed(1)}%`
                        : 'N/A'}
                    </td>
                    <td className="py-3 px-4 text-gray-400">
                      {player.estimated_capacity || 'N/A'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </motion.div>
      )}

      {/* Tactical Questions */}
      {requires_user_input && tactical_questions && tactical_questions.length > 0 && (
        <TacticalQuestions questions={tactical_questions} />
      )}

      {/* Price Analysis */}
      {initial_analysis.price_ranges && initial_analysis.price_ranges.length > 0 && (
        <motion.div
          className="card p-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h2 className="text-2xl font-bold mb-6 gradient-text">Price Analysis</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {initial_analysis.price_ranges.map((price, index) => (
              <div key={index} className="bg-dark-800/50 rounded-lg p-4">
                <p className="text-sm text-gray-400 mb-2">{price.price_type}</p>
                <div className="space-y-1">
                  <div className="flex justify-between">
                    <span className="text-gray-400">Min:</span>
                    <span className="font-semibold">
                      ${price.min_price.toLocaleString()} {price.currency}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-400">Avg:</span>
                    <span className="font-semibold text-primary-400">
                      ${price.average_price.toLocaleString()} {price.currency}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-400">Max:</span>
                    <span className="font-semibold">
                      ${price.max_price.toLocaleString()} {price.currency}
                    </span>
                  </div>
                </div>
                <p className="text-xs text-gray-500 mt-2">{price.unit}</p>
              </div>
            ))}
          </div>

          {/* Price Factors */}
          {initial_analysis.price_factors && (
            <div className="mt-6 bg-dark-800/50 rounded-lg p-4">
              <h3 className="font-semibold text-lg mb-3">Factors Affecting Price</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {initial_analysis.price_factors.raw_materials &&
                  initial_analysis.price_factors.raw_materials.length > 0 && (
                    <div>
                      <p className="text-sm text-gray-400 mb-1">Raw Materials:</p>
                      <ul className="list-disc list-inside text-sm">
                        {initial_analysis.price_factors.raw_materials.map((mat, i) => (
                          <li key={i}>{mat}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                {initial_analysis.price_factors.geopolitical &&
                  initial_analysis.price_factors.geopolitical.length > 0 && (
                    <div>
                      <p className="text-sm text-gray-400 mb-1">Geopolitical:</p>
                      <ul className="list-disc list-inside text-sm">
                        {initial_analysis.price_factors.geopolitical.map((factor, i) => (
                          <li key={i}>{factor}</li>
                        ))}
                      </ul>
                    </div>
                  )}
              </div>
            </div>
          )}
        </motion.div>
      )}
    </div>
  )
}

export default AnalysisDashboard
