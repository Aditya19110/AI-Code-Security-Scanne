import React from 'react'
import {
  FaExclamationTriangle,
  FaBug,
  FaLightbulb,
  FaChartLine,
  FaCheckCircle,
  FaTimesCircle,
} from 'react-icons/fa'

const Results = ({ results }) => {
  const {
    filename,
    language,
    vulnerabilities = [],
    bugs = [],
    metrics,
    ai_insights = [],
    security_score,
    overall_status,
  } = results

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

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'critical':
        return 'bg-danger-600 text-white'
      case 'high':
        return 'bg-danger-500 text-white'
      case 'medium':
        return 'bg-warning-500 text-white'
      case 'low':
        return 'bg-warning-300 text-slate-900'
      default:
        return 'bg-slate-600 text-white'
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-slate-800 rounded-lg p-6">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h2 className="text-2xl font-bold text-white">{filename}</h2>
            <p className="text-slate-400">Language: {language}</p>
          </div>
          <div className="text-right">
            <div className={`text-4xl font-bold ${getStatusColor(overall_status)}`}>
              {security_score}
            </div>
            <p className="text-slate-400 text-sm">Security Score</p>
          </div>
        </div>

        {/* Overall Status */}
        <div className="flex items-center space-x-2 text-lg">
          {getStatusIcon(overall_status)}
          <span className={`font-semibold ${getStatusColor(overall_status)}`}>
            Status: {overall_status.toUpperCase()}
          </span>
        </div>
      </div>

      {/* Metrics */}
      <div className="grid md:grid-cols-3 gap-4">
        <MetricCard
          icon={<FaChartLine className="text-primary-500" />}
          label="Lines of Code"
          value={metrics.lines_of_code}
        />
        <MetricCard
          icon={<FaChartLine className="text-warning-500" />}
          label="Complexity"
          value={metrics.complexity.toFixed(2)}
        />
        <MetricCard
          icon={<FaChartLine className="text-success-500" />}
          label="Maintainability"
          value={metrics.maintainability_index.toFixed(1)}
        />
      </div>

      {/* Vulnerabilities */}
      {vulnerabilities.length > 0 && (
        <div className="bg-slate-800 rounded-lg p-6">
          <div className="flex items-center space-x-2 mb-4">
            <FaExclamationTriangle className="text-danger-500 text-2xl" />
            <h3 className="text-xl font-bold text-white">
              Vulnerabilities ({vulnerabilities.length})
            </h3>
          </div>
          <div className="space-y-4">
            {vulnerabilities.map((vuln, index) => (
              <VulnerabilityCard key={index} vulnerability={vuln} />
            ))}
          </div>
        </div>
      )}

      {/* Bugs */}
      {bugs.length > 0 && (
        <div className="bg-slate-800 rounded-lg p-6">
          <div className="flex items-center space-x-2 mb-4">
            <FaBug className="text-warning-500 text-2xl" />
            <h3 className="text-xl font-bold text-white">
              Code Issues ({bugs.length})
            </h3>
          </div>
          <div className="space-y-3">
            {bugs.map((bug, index) => (
              <BugCard key={index} bug={bug} />
            ))}
          </div>
        </div>
      )}

      {/* AI Insights */}
      {ai_insights.length > 0 && (
        <div className="bg-slate-800 rounded-lg p-6">
          <div className="flex items-center space-x-2 mb-4">
            <FaLightbulb className="text-warning-400 text-2xl" />
            <h3 className="text-xl font-bold text-white">AI Insights</h3>
          </div>
          <div className="space-y-3">
            {ai_insights.map((insight, index) => (
              <InsightCard key={index} insight={insight} />
            ))}
          </div>
        </div>
      )}

      {/* Success Message */}
      {vulnerabilities.length === 0 && bugs.length === 0 && (
        <div className="bg-success-900/20 border border-success-500 rounded-lg p-6 text-center">
          <FaCheckCircle className="text-success-500 text-5xl mx-auto mb-4" />
          <h3 className="text-xl font-bold text-success-400 mb-2">
            No Issues Found!
          </h3>
          <p className="text-slate-300">
            Your code looks secure and well-written.
          </p>
        </div>
      )}
    </div>
  )
}

const MetricCard = ({ icon, label, value }) => (
  <div className="bg-slate-700 rounded-lg p-4 flex items-center space-x-3">
    <div className="text-2xl">{icon}</div>
    <div>
      <div className="text-2xl font-bold text-white">{value}</div>
      <div className="text-slate-400 text-sm">{label}</div>
    </div>
  </div>
)

const VulnerabilityCard = ({ vulnerability }) => {
  const severityColor = {
    critical: 'bg-danger-600',
    high: 'bg-danger-500',
    medium: 'bg-warning-500',
    low: 'bg-warning-300 text-slate-900',
  }[vulnerability.severity]

  return (
    <div className="bg-slate-700 rounded-lg p-4 border-l-4 border-danger-500">
      <div className="flex items-start justify-between mb-2">
        <div className="flex-1">
          <div className="flex items-center space-x-2 mb-2">
            <span
              className={`px-2 py-1 rounded text-xs font-semibold ${severityColor}`}
            >
              {vulnerability.severity.toUpperCase()}
            </span>
            <span className="text-slate-400 text-sm">
              Line {vulnerability.line}
            </span>
          </div>
          <h4 className="text-white font-semibold mb-1">
            {vulnerability.message}
          </h4>
          <p className="text-slate-300 text-sm mb-2">
            {vulnerability.description}
          </p>
        </div>
      </div>
      <div className="bg-slate-800 rounded p-3 mt-2">
        <p className="text-sm text-slate-300">
          <span className="text-success-400 font-semibold">💡 Suggestion: </span>
          {vulnerability.suggestion}
        </p>
        {vulnerability.fixed_code && (
          <div className="mt-2">
            <p className="text-xs text-slate-400 mb-1">Fixed code:</p>
            <pre className="bg-slate-900 rounded p-2 text-xs text-green-400 overflow-x-auto">
              {vulnerability.fixed_code}
            </pre>
          </div>
        )}
      </div>
    </div>
  )
}

const BugCard = ({ bug }) => (
  <div className="bg-slate-700 rounded-lg p-4 border-l-4 border-warning-500">
    <div className="flex items-center space-x-2 mb-2">
      <span className="px-2 py-1 bg-warning-500 text-white rounded text-xs font-semibold">
        {bug.severity.toUpperCase()}
      </span>
      <span className="text-slate-400 text-sm">Line {bug.line}</span>
    </div>
    <p className="text-white font-semibold mb-1">{bug.message}</p>
    <p className="text-slate-300 text-sm">
      <span className="text-warning-400">💡 </span>
      {bug.suggestion}
    </p>
  </div>
)

const InsightCard = ({ insight }) => {
  const priorityColor = {
    high: 'border-danger-500',
    medium: 'border-warning-500',
    low: 'border-primary-500',
  }[insight.priority]

  return (
    <div className={`bg-slate-700 rounded-lg p-4 border-l-4 ${priorityColor}`}>
      <div className="flex items-center space-x-2 mb-2">
        <span className="text-slate-400 text-sm font-semibold">
          {insight.category.toUpperCase()}
        </span>
      </div>
      <p className="text-slate-300">{insight.message}</p>
      {insight.suggested_code && (
        <pre className="mt-2 bg-slate-900 rounded p-2 text-xs text-primary-400 overflow-x-auto">
          {insight.suggested_code}
        </pre>
      )}
    </div>
  )
}

export default Results
