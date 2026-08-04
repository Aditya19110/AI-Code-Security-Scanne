# CodeGuard AI (AI Code Security Scanner)

An advanced, AI-powered code review and vulnerability detection system designed to analyze source code for security flaws, maintainability issues, and potential bugs. It features a React frontend and a FastAPI Python backend, integrating static analysis and AI-driven code evaluation.

## Features

- **AI-Powered Code Review**: Context-aware vulnerability detection using AI models.
- **Multi-Language Support**: Analyzes code across various programming languages.
- **GitHub Integration**: Direct repository scanning and PR evaluation.
- **Interactive Dashboard**: Modern React-based UI to view security reports and metrics.
- **RESTful API**: Fast and scalable FastAPI backend for seamless integration.
- **Automated Scanners**: Built-in static application security testing (SAST).

## Tech Stack

- **Backend**: Python 3.9+, FastAPI, Uvicorn, SQLAlchemy
- **Frontend**: Node.js, React, Tailwind CSS (or similar UI framework)
- **AI Engine**: Python-based AI model integration
- **Database**: SQLite (default) / PostgreSQL support

## Quick Start

### Prerequisites

- **Python 3.9+**
- **Node.js 18+**

### Automated Setup (Recommended)

Run the included quick-start script to automatically install all dependencies and start both the backend and frontend servers:

```bash
chmod +x start.sh
./start.sh
```

### Manual Setup

#### 1. Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
*Be sure to edit `.env` and add your necessary API keys (e.g., GitHub tokens, AI API keys).*

Start the FastAPI server:
```bash
python main.py
```
API Documentation will be available at `http://localhost:8000/docs`.

#### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```
The application will be accessible at `http://localhost:3000`.

## Architecture Overview

- `/backend`: FastAPI server handling business logic, AI routing, and GitHub API interactions.
- `/frontend`: React application providing the user interface and dashboard.
- `/ai_engine`: Neural network models, prompts, and code-parsing AI logic.
- `/scanners`: Traditional static analysis rule engines and regex matchers.
- `/database`: Database models and schema migrations.

## License

This project is licensed under the [MIT License](LICENSE).
