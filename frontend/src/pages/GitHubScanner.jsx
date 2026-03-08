import React, { useState } from 'react'
import axios from 'axios'
import { toast } from 'react-toastify'
import { FaGithub, FaSpinner, FaSearch } from 'react-icons/fa'

const GitHubScanner = () => {
  const [repoUrl, setRepoUrl] = useState('')
  const [branch, setBranch] = useState('main')
  const [loading, setLoading] = useState(false)
  const [scanResult, setScanResult] = useState(null)

  const handleScan = async () => {
    if (!repoUrl.trim()) {
      toast.warning('Please enter a GitHub repository URL')
      return
    }

    setLoading(true)

    try {
      const response = await axios.post('/api/github/scan-repo', {
        repo_url: repoUrl,
        branch: branch || 'main',
      })
      setScanResult(response.data)
      toast.success('Repository scan completed!')
    } catch (error) {
      toast.error('Scan failed: ' + (error.response?.data?.detail || error.message))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-5xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">
          GitHub Repository Scanner
        </h1>
        <p className="text-slate-400">
          Scan entire GitHub repositories for security vulnerabilities
        </p>
      </div>

      {/* Scan Form */}
      <div className="bg-slate-800 rounded-lg p-6 mb-6">
        <div className="space-y-4">
          <div>
            <label className="block text-slate-300 mb-2 font-semibold">
              Repository URL
            </label>
            <input
              type="text"
              value={repoUrl}
              onChange={(e) => setRepoUrl(e.target.value)}
              placeholder="https://github.com/username/repository"
              className="w-full bg-slate-700 text-white px-4 py-3 rounded-lg border border-slate-600 focus:outline-none focus:border-primary-500"
            />
          </div>

          <div>
            <label className="block text-slate-300 mb-2 font-semibold">
              Branch
            </label>
            <input
              type="text"
              value={branch}
              onChange={(e) => setBranch(e.target.value)}
              placeholder="main"
              className="w-full bg-slate-700 text-white px-4 py-3 rounded-lg border border-slate-600 focus:outline-none focus:border-primary-500"
            />
          </div>

          <button
            onClick={handleScan}
            disabled={loading}
            className="w-full bg-primary-600 hover:bg-primary-700 disabled:bg-slate-600 text-white px-6 py-3 rounded-lg font-semibold transition-colors flex items-center justify-center space-x-2"
          >
            {loading ? (
              <>
                <FaSpinner className="animate-spin" />
                <span>Scanning Repository...</span>
              </>
            ) : (
              <>
                <FaSearch />
                <span>Scan Repository</span>
              </>
            )}
          </button>
        </div>
      </div>

      {/* Example Repositories */}
      <div className="bg-slate-800 rounded-lg p-6 mb-6">
        <h3 className="text-white font-semibold mb-3">Example Repositories</h3>
        <div className="space-y-2">
          <button
            onClick={() => setRepoUrl('https://github.com/django/django')}
            className="w-full text-left bg-slate-700 hover:bg-slate-600 text-slate-300 px-4 py-2 rounded transition-colors"
          >
            https://github.com/django/django
          </button>
          <button
            onClick={() => setRepoUrl('https://github.com/pallets/flask')}
            className="w-full text-left bg-slate-700 hover:bg-slate-600 text-slate-300 px-4 py-2 rounded transition-colors"
          >
            https://github.com/pallets/flask
          </button>
        </div>
      </div>

      {/* Scan Results */}
      {scanResult && (
        <div className="bg-slate-800 rounded-lg p-6">
          <div className="flex items-center space-x-3 mb-6">
            <FaGithub className="text-3xl text-white" />
            <div>
              <h2 className="text-xl font-bold text-white">
                {scanResult.repository}
              </h2>
              <p className="text-slate-400">Branch: {scanResult.branch}</p>
            </div>
          </div>

          {/* Statistics */}
          <div className="grid md:grid-cols-2 gap-4 mb-6">
            <StatCard label="Files Scanned" value={scanResult.files_scanned} />
            <StatCard label="Total Issues" value={scanResult.total_issues} />
            <StatCard
              label="Critical"
              value={scanResult.critical_issues}
              color="text-danger-500"
            />
            <StatCard
              label="High"
              value={scanResult.high_issues}
              color="text-danger-400"
            />
            <StatCard
              label="Medium"
              value={scanResult.medium_issues}
              color="text-warning-500"
            />
            <StatCard
              label="Low"
              value={scanResult.low_issues}
              color="text-warning-300"
            />
          </div>

          {/* Security Score */}
          <div className="bg-slate-700 rounded-lg p-6 text-center">
            <p className="text-slate-400 mb-2">Security Score</p>
            <div className="text-5xl font-bold text-primary-500">
              {scanResult.security_score}
            </div>
            <div className="mt-4">
              <div className="w-full bg-slate-600 rounded-full h-4">
                <div
                  className="bg-primary-500 h-4 rounded-full transition-all"
                  style={{ width: `${scanResult.security_score}%` }}
                ></div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

const StatCard = ({ label, value, color = 'text-white' }) => (
  <div className="bg-slate-700 rounded-lg p-4">
    <div className={`text-3xl font-bold ${color}`}>{value}</div>
    <div className="text-slate-400 text-sm">{label}</div>
  </div>
)

export default GitHubScanner
