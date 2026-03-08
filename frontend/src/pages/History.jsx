import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { toast } from 'react-toastify'
import { FaHistory, FaSpinner, FaCheckCircle, FaExclamationTriangle, FaTimesCircle } from 'react-icons/fa'

const History = () => {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    try {
      const response = await axios.get('/api/analysis/history?limit=20')
      setHistory(response.data.results || [])
    } catch (error) {
      toast.error('Failed to fetch history')
      setHistory([])
    } finally {
      setLoading(false)
    }
  }

  const getStatusIcon = (status) => {
    switch (status) {
      case 'safe':
        return <FaCheckCircle className="text-success-500" />
      case 'warning':
        return <FaExclamationTriangle className="text-warning-500" />
      case 'critical':
        return <FaTimesCircle className="text-danger-500" />
      default:
        return null
    }
  }

  const getStatusColor = (status) => {
    switch (status) {
      case 'safe':
        return 'text-success-500'
      case 'warning':
        return 'text-warning-500'
      case 'critical':
        return 'text-danger-500'
      default:
        return 'text-slate-500'
    }
  }

  if (loading) {
    return (
      <div className="max-w-5xl mx-auto text-center py-16">
        <FaSpinner className="animate-spin text-5xl text-primary-500 mx-auto mb-4" />
        <p className="text-slate-300">Loading history...</p>
      </div>
    )
  }

  return (
    <div className="max-w-5xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Analysis History</h1>
        <p className="text-slate-400">
          View your previous code analysis results
        </p>
      </div>

      {history.length === 0 ? (
        <div className="bg-slate-800 rounded-lg p-12 text-center">
          <FaHistory className="text-5xl text-slate-600 mx-auto mb-4" />
          <h3 className="text-xl font-semibold text-slate-400 mb-2">
            No Analysis History
          </h3>
          <p className="text-slate-500">
            Start analyzing code to see your history here
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {history.map((item, index) => (
            <HistoryCard key={index} item={item} />
          ))}
        </div>
      )}
    </div>
  )
}

const HistoryCard = ({ item }) => {
  const {
    filename,
    language,
    security_score,
    overall_status,
    vulnerabilities_count = 0,
    bugs_count = 0,
    analyzed_at,
  } = item

  const getStatusIcon = (status) => {
    switch (status) {
      case 'safe':
        return <FaCheckCircle className="text-success-500" />
      case 'warning':
        return <FaExclamationTriangle className="text-warning-500" />
      case 'critical':
        return <FaTimesCircle className="text-danger-500" />
      default:
        return null
    }
  }

  const getStatusColor = (status) => {
    switch (status) {
      case 'safe':
        return 'text-success-500'
      case 'warning':
        return 'text-warning-500'
      case 'critical':
        return 'text-danger-500'
      default:
        return 'text-slate-500'
    }
  }

  return (
    <div className="bg-slate-800 rounded-lg p-6 hover:bg-slate-750 transition-colors">
      <div className="flex items-center justify-between">
        <div className="flex-1">
          <div className="flex items-center space-x-3 mb-2">
            {getStatusIcon(overall_status)}
            <h3 className="text-lg font-semibold text-white">{filename}</h3>
            <span className="px-2 py-1 bg-slate-700 text-slate-300 rounded text-xs">
              {language}
            </span>
          </div>
          <div className="flex items-center space-x-6 text-sm text-slate-400">
            <span>Vulnerabilities: {vulnerabilities_count}</span>
            <span>Bugs: {bugs_count}</span>
            <span>
              {analyzed_at
                ? new Date(analyzed_at).toLocaleString()
                : 'Recently analyzed'}
            </span>
          </div>
        </div>
        <div className="text-right">
          <div className={`text-3xl font-bold ${getStatusColor(overall_status)}`}>
            {security_score}
          </div>
          <p className="text-slate-400 text-xs">Score</p>
        </div>
      </div>
    </div>
  )
}

export default History
