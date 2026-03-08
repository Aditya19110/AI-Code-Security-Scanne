import React from 'react'
import { Link } from 'react-router-dom'
import { 
  FaShieldAlt, 
  FaCode, 
  FaBug, 
  FaLightbulb, 
  FaGithub,
  FaRocket,
  FaChartLine
} from 'react-icons/fa'

const Home = () => {
  return (
    <div className="max-w-7xl mx-auto">
      {/* Hero Section */}
      <div className="text-center py-16">
        <div className="flex justify-center mb-6">
          <FaShieldAlt className="text-primary-500 text-7xl" />
        </div>
        <h1 className="text-5xl font-bold text-white mb-4">
          CodeGuard AI
        </h1>
        <p className="text-xl text-slate-300 mb-8 max-w-2xl mx-auto">
          AI-powered code review and vulnerability detection system
        </p>
        <div className="flex justify-center space-x-4">
          <Link
            to="/analyze"
            className="bg-primary-600 hover:bg-primary-700 text-white px-8 py-3 rounded-lg font-semibold transition-colors flex items-center space-x-2"
          >
            <FaCode />
            <span>Start Analyzing</span>
          </Link>
          <Link
            to="/github"
            className="bg-slate-700 hover:bg-slate-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors flex items-center space-x-2"
          >
            <FaGithub />
            <span>Scan Repository</span>
          </Link>
        </div>
      </div>

      {/* Features */}
      <div className="grid md:grid-cols-3 gap-8 py-16">
        <FeatureCard
          icon={<FaShieldAlt className="text-4xl text-primary-500" />}
          title="Security Scanner"
          description="Detect SQL injection, XSS, command injection, and other vulnerabilities using AI and static analysis tools."
        />
        <FeatureCard
          icon={<FaBug className="text-4xl text-danger-500" />}
          title="Bug Detection"
          description="Identify code quality issues, potential bugs, and anti-patterns automatically."
        />
        <FeatureCard
          icon={<FaLightbulb className="text-4xl text-warning-500" />}
          title="AI Insights"
          description="Get AI-powered suggestions and explanations for better code quality and security."
        />
        <FeatureCard
          icon={<FaChartLine className="text-4xl text-success-500" />}
          title="Security Score"
          description="Receive a security score (0-100) based on comprehensive code analysis."
        />
        <FeatureCard
          icon={<FaGithub className="text-4xl text-slate-400" />}
          title="GitHub Integration"
          description="Scan entire repositories and integrate with your development workflow."
        />
        <FeatureCard
          icon={<FaRocket className="text-4xl text-primary-400" />}
          title="Fast Analysis"
          description="Get instant feedback on code security and quality with our optimized engine."
        />
      </div>

      {/* Tech Stack */}
      <div className="bg-slate-800 rounded-lg p-8 mt-16">
        <h2 className="text-2xl font-bold text-white mb-6 text-center">
          Powered By
        </h2>
        <div className="grid md:grid-cols-4 gap-6">
          <TechItem name="CodeBERT" description="AI Code Understanding" />
          <TechItem name="GPT-4" description="LLM Explanations" />
          <TechItem name="Bandit" description="Python Security" />
          <TechItem name="Semgrep" description="Multi-language Analysis" />
        </div>
      </div>

      {/* How It Works */}
      <div className="py-16">
        <h2 className="text-3xl font-bold text-white mb-8 text-center">
          How It Works
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          <StepCard
            number="1"
            title="Upload Code"
            description="Upload your code file or paste code directly into the editor."
          />
          <StepCard
            number="2"
            title="AI Analysis"
            description="Our AI engine analyzes your code for security vulnerabilities and bugs."
          />
          <StepCard
            number="3"
            title="Get Results"
            description="Review detailed findings with AI-powered suggestions and fixes."
          />
        </div>
      </div>
    </div>
  )
}

const FeatureCard = ({ icon, title, description }) => (
  <div className="bg-slate-800 rounded-lg p-6 hover:bg-slate-700 transition-colors">
    <div className="mb-4">{icon}</div>
    <h3 className="text-xl font-semibold text-white mb-2">{title}</h3>
    <p className="text-slate-400">{description}</p>
  </div>
)

const TechItem = ({ name, description }) => (
  <div className="text-center">
    <div className="bg-slate-700 rounded-lg p-4 mb-2">
      <p className="text-white font-semibold">{name}</p>
    </div>
    <p className="text-slate-400 text-sm">{description}</p>
  </div>
)

const StepCard = ({ number, title, description }) => (
  <div className="text-center">
    <div className="inline-block bg-primary-600 text-white font-bold text-2xl w-12 h-12 rounded-full flex items-center justify-center mb-4">
      {number}
    </div>
    <h3 className="text-xl font-semibold text-white mb-2">{title}</h3>
    <p className="text-slate-400">{description}</p>
  </div>
)

export default Home
