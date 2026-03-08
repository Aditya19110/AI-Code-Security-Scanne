import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { FaShieldAlt, FaCode, FaHistory, FaGithub } from 'react-icons/fa'

const Navbar = () => {
  const location = useLocation()

  const isActive = (path) => {
    return location.pathname === path
      ? 'bg-primary-600 text-white'
      : 'text-slate-300 hover:bg-slate-700 hover:text-white'
  }

  return (
    <nav className="bg-slate-800 shadow-lg border-b border-slate-700">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3">
            <FaShieldAlt className="text-primary-500 text-3xl" />
            <div>
              <h1 className="text-xl font-bold text-white">CodeGuard AI</h1>
              <p className="text-xs text-slate-400">Security Scanner</p>
            </div>
          </Link>

          {/* Navigation Links */}
          <div className="flex space-x-2">
            <Link
              to="/"
              className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${isActive(
                '/'
              )}`}
            >
              Home
            </Link>
            <Link
              to="/analyze"
              className={`px-4 py-2 rounded-md text-sm font-medium transition-colors flex items-center space-x-2 ${isActive(
                '/analyze'
              )}`}
            >
              <FaCode />
              <span>Analyze Code</span>
            </Link>
            <Link
              to="/github"
              className={`px-4 py-2 rounded-md text-sm font-medium transition-colors flex items-center space-x-2 ${isActive(
                '/github'
              )}`}
            >
              <FaGithub />
              <span>GitHub Scan</span>
            </Link>
            <Link
              to="/history"
              className={`px-4 py-2 rounded-md text-sm font-medium transition-colors flex items-center space-x-2 ${isActive(
                '/history'
              )}`}
            >
              <FaHistory />
              <span>History</span>
            </Link>
          </div>
        </div>
      </div>
    </nav>
  )
}

export default Navbar
