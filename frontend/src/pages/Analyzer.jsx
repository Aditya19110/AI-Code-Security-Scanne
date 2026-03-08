import React, { useState } from 'react'
import axios from 'axios'
import { toast } from 'react-toastify'
import { FaUpload, FaCode, FaSpinner } from 'react-icons/fa'
import Editor from '@monaco-editor/react'
import Results from '../components/Results'

const Analyzer = () => {
  const [code, setCode] = useState('')
  const [language, setLanguage] = useState('python')
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [uploadMethod, setUploadMethod] = useState('text') // 'text' or 'file'

  const handleFileUpload = async (event) => {
    const file = event.target.files[0]
    if (!file) return

    setLoading(true)
    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await axios.post('/api/analysis/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      setResults(response.data)
      toast.success('Code analyzed successfully!')
    } catch (error) {
      toast.error('Analysis failed: ' + (error.response?.data?.detail || error.message))
    } finally {
      setLoading(false)
    }
  }

  const handleTextAnalysis = async () => {
    if (!code.trim()) {
      toast.warning('Please enter some code to analyze')
      return
    }

    setLoading(true)

    try {
      const response = await axios.post('/api/analysis/text', {
        code,
        language,
        filename: `code.${language}`,
      })
      setResults(response.data)
      toast.success('Code analyzed successfully!')
    } catch (error) {
      toast.error('Analysis failed: ' + (error.response?.data?.detail || error.message))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Code Analyzer</h1>
        <p className="text-slate-400">
          Upload a file or paste your code for security analysis
        </p>
      </div>

      {/* Upload Method Toggle */}
      <div className="flex space-x-4 mb-6">
        <button
          onClick={() => setUploadMethod('text')}
          className={`px-6 py-2 rounded-lg font-semibold transition-colors flex items-center space-x-2 ${
            uploadMethod === 'text'
              ? 'bg-primary-600 text-white'
              : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
          }`}
        >
          <FaCode />
          <span>Paste Code</span>
        </button>
        <button
          onClick={() => setUploadMethod('file')}
          className={`px-6 py-2 rounded-lg font-semibold transition-colors flex items-center space-x-2 ${
            uploadMethod === 'file'
              ? 'bg-primary-600 text-white'
              : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
          }`}
        >
          <FaUpload />
          <span>Upload File</span>
        </button>
      </div>

      {/* File Upload */}
      {uploadMethod === 'file' && (
        <div className="bg-slate-800 rounded-lg p-8 mb-6">
          <div className="border-2 border-dashed border-slate-600 rounded-lg p-12 text-center hover:border-primary-500 transition-colors">
            <FaUpload className="text-5xl text-slate-400 mx-auto mb-4" />
            <p className="text-slate-300 mb-4">
              Click to upload or drag and drop
            </p>
            <p className="text-slate-500 text-sm mb-4">
              Supported: .py, .js, .ts, .java, .go, .php, .c, .cpp, .rs
            </p>
            <input
              type="file"
              onChange={handleFileUpload}
              className="hidden"
              id="file-upload"
              accept=".py,.js,.ts,.java,.go,.php,.c,.cpp,.rs,.rb,.cs"
            />
            <label
              htmlFor="file-upload"
              className="bg-primary-600 hover:bg-primary-700 text-white px-6 py-2 rounded-lg cursor-pointer inline-block transition-colors"
            >
              Select File
            </label>
          </div>
        </div>
      )}

      {/* Text Editor */}
      {uploadMethod === 'text' && (
        <div className="bg-slate-800 rounded-lg p-6 mb-6">
          {/* Language Selector */}
          <div className="mb-4">
            <label className="block text-slate-300 mb-2 font-semibold">
              Programming Language
            </label>
            <select
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="bg-slate-700 text-white px-4 py-2 rounded-lg border border-slate-600 focus:outline-none focus:border-primary-500"
            >
              <option value="python">Python</option>
              <option value="javascript">JavaScript</option>
              <option value="typescript">TypeScript</option>
              <option value="java">Java</option>
              <option value="go">Go</option>
              <option value="php">PHP</option>
              <option value="c">C</option>
              <option value="cpp">C++</option>
              <option value="rust">Rust</option>
              <option value="ruby">Ruby</option>
            </select>
          </div>

          {/* Code Editor */}
          <div className="border border-slate-700 rounded-lg overflow-hidden">
            <Editor
              height="400px"
              language={language}
              value={code}
              onChange={(value) => setCode(value || '')}
              theme="vs-dark"
              options={{
                minimap: { enabled: false },
                fontSize: 14,
                lineNumbers: 'on',
                scrollBeyondLastLine: false,
                automaticLayout: true,
              }}
            />
          </div>

          {/* Analyze Button */}
          <div className="mt-4">
            <button
              onClick={handleTextAnalysis}
              disabled={loading}
              className="bg-primary-600 hover:bg-primary-700 disabled:bg-slate-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors flex items-center space-x-2"
            >
              {loading ? (
                <>
                  <FaSpinner className="animate-spin" />
                  <span>Analyzing...</span>
                </>
              ) : (
                <>
                  <FaCode />
                  <span>Analyze Code</span>
                </>
              )}
            </button>
          </div>
        </div>
      )}

      {/* Loading Indicator */}
      {loading && (
        <div className="bg-slate-800 rounded-lg p-8 text-center">
          <FaSpinner className="animate-spin text-5xl text-primary-500 mx-auto mb-4" />
          <p className="text-slate-300 text-lg">
            Analyzing your code with AI...
          </p>
          <p className="text-slate-500 text-sm mt-2">
            This may take a few seconds
          </p>
        </div>
      )}

      {/* Results */}
      {results && !loading && <Results results={results} />}
    </div>
  )
}

export default Analyzer
