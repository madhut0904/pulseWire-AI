# PulseWire AI 🚀

**PulseWire AI** is an autonomous news intelligence and multi-platform publishing orchestration system. It leverages a team of AI agents (powered by CrewAI and Google Gemini) to monitor news, verify sources, conduct deep research, generate comprehensive articles, and autonomously publish social media updates across platforms like Telegram, Discord, and Reddit.

## 🌟 Key Features

- **Autonomous Agent Orchestration**: A multi-agent pipeline using `CrewAI` (NewsScanner, SourceVerifier, DeepResearcher, ContentGenie, SocialPostAgent, PubMaster).
- **FastAPI Backend**: High-performance, asynchronous REST API for triggering webhooks and monitoring workflow progress.
- **Real-Time Tracing**: Every agent thought, decision, and API action is recorded in MongoDB as a system trace.
- **Dynamic React/Vite Frontend**: A sleek, modern dashboard with real-time UI updates, progress tracking, and log streaming.
- **Multi-Platform Publishing**: Automatically formats and publishes final AI-generated content to Discord, Telegram, and Reddit via their native APIs.
- **Resilient AI Execution**: Intelligent retry mechanisms and simulated fallback modes if API rate limits are hit.

## 🛠️ Technology Stack

- **Frontend**: React, Vite, TailwindCSS, Framer Motion, Axios, React Router.
- **Backend**: Python, FastAPI, CrewAI, Google Gemini API, Motor (Async MongoDB).
- **Database**: MongoDB Atlas.
- **Publishing APIs**: Telegram Bot API, Discord Webhooks, PRAW (Reddit).

## 🚀 Quickstart Guide

### 1. Clone the repository
```bash
git clone https://github.com/madhut0904/pulseWire-AI.git
cd pulseWire-AI
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

Create a `.env` file in the `backend/` directory based on `.env.example`:
```env
MONGODB_URI=your_mongodb_connection_string
DATABASE_NAME=pulsewire_db
PORT=8000
ALLOWED_ORIGINS=http://localhost:5173

GEMINI_API_KEY=your_gemini_api_key

TELEGRAM_BOT_TOKEN=your_telegram_token
TELEGRAM_CHAT_ID=your_channel_id

DISCORD_WEBHOOK_URL=your_discord_webhook

REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_secret
REDDIT_USERNAME=your_username
REDDIT_PASSWORD=your_password
```

Start the backend server:
```bash
python main.py
```

### 3. Frontend Setup
Open a new terminal window:
```bash
cd frontend
npm install
npm run dev
```

### 4. Triggering a Workflow
Once both servers are running, access the dashboard at `http://localhost:5173`.
Click the **"New Workflow"** button to simulate a breaking news event and watch the agents work in real time!

---
*Built by Madhu.*
