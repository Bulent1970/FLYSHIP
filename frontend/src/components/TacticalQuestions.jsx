import { useState } from 'react'
import { motion } from 'framer-motion'
import { HelpCircle, CheckCircle } from 'lucide-react'

const TacticalQuestions = ({ questions }) => {
  const [answers, setAnswers] = useState({})

  const handleAnswer = (questionType, answer) => {
    setAnswers((prev) => ({
      ...prev,
      [questionType]: answer,
    }))
  }

  const handleSubmit = () => {
    console.log('User answers:', answers)
    // TODO: Call refineAnalysis API
    alert('Analysis refinement will be implemented. Your answers: ' + JSON.stringify(answers))
  }

  const allRequiredAnswered = questions
    .filter((q) => q.required)
    .every((q) => answers[q.question_type])

  return (
    <motion.div
      className="card p-6 border-2 border-primary-600"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <div className="flex items-center space-x-3 mb-6">
        <HelpCircle className="w-8 h-8 text-primary-500" />
        <div>
          <h2 className="text-2xl font-bold gradient-text">Tactical Questions</h2>
          <p className="text-sm text-gray-400">
            Answer these questions for more specific recommendations
          </p>
        </div>
      </div>

      <div className="space-y-6">
        {questions.map((question, index) => (
          <motion.div
            key={index}
            className="bg-dark-800/50 rounded-lg p-4"
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <div className="flex items-start justify-between mb-3">
              <p className="font-semibold text-gray-200">
                {question.question}
                {question.required && <span className="text-red-400 ml-1">*</span>}
              </p>
              {answers[question.question_type] && (
                <CheckCircle className="w-5 h-5 text-green-400 flex-shrink-0" />
              )}
            </div>

            {question.options ? (
              <div className="space-y-2">
                {question.options.map((option, optIndex) => (
                  <button
                    key={optIndex}
                    onClick={() => handleAnswer(question.question_type, option)}
                    className={`w-full text-left px-4 py-3 rounded-lg border transition-all ${
                      answers[question.question_type] === option
                        ? 'bg-primary-600 border-primary-500 text-white'
                        : 'bg-dark-700 border-dark-600 hover:border-primary-500 text-gray-300'
                    }`}
                  >
                    {option}
                  </button>
                ))}
              </div>
            ) : (
              <input
                type="text"
                placeholder="Type your answer..."
                value={answers[question.question_type] || ''}
                onChange={(e) => handleAnswer(question.question_type, e.target.value)}
                className="input-field w-full"
              />
            )}
          </motion.div>
        ))}
      </div>

      <div className="mt-6">
        <button
          onClick={handleSubmit}
          disabled={!allRequiredAnswered}
          className={`btn-primary w-full ${
            !allRequiredAnswered ? 'opacity-50 cursor-not-allowed' : ''
          }`}
        >
          Refine Analysis
        </button>
        {!allRequiredAnswered && (
          <p className="text-xs text-gray-400 mt-2 text-center">
            Please answer all required questions (*)
          </p>
        )}
      </div>
    </motion.div>
  )
}

export default TacticalQuestions
