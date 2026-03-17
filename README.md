<div align="center">

# 🔨 BugForge AI

### Autonomous AI-Powered Bug Fix Pipeline

**BugForge AI** is an end-to-end agentic platform that bridges Jira bug tracking and GitHub pull requests — fully automated. It ingests a Jira ticket, clones your repository, scans the codebase for relevant files using dynamic RAG, synthesizes a precise code fix using **Google Gemini 2.5 Flash**, validates it inside an ephemeral Docker sandbox, and opens a Pull Request — all without a single line of manual code.

[![Tech Stack](https://img.shields.io/badge/Backend-FastAPI%20%7C%20Python-blue?style=for-the-badge)](https://fastapi.tiangolo.com/)
[![AI Engine](https://img.shields.io/badge/AI-Google%20Gemini%202.5%20Flash-orange?style=for-the-badge)](https://ai.google.dev/)
[![Frontend](https://img.shields.io/badge/Frontend-React%2019%20%7C%20Tailwind-teal?style=for-the-badge)](https://react.dev/)
[![Database](https://img.shields.io/badge/Database-PostgreSQL-336791?style=for-the-badge)](https://postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📌 What is BugForge?

Most developer tools stop at surfacing bugs. BugForge goes further — it **fixes them automatically**.

| Traditional Workflow | BugForge Workflow |
|---|---|
| Developer reads Jira ticket | Jira webhook fires automatically |
| Developer clones repo manually | Agent securely clones repo via GitHub PAT |
| Developer scans files for the bug | RAG engine scans relevant files dynamically |
| Developer writes a fix | Gemini 2.5 Flash synthesizes a precise JSON patch |
| Developer runs tests | Ephemeral Docker sandbox runs `pytest` |
| Developer opens a PR manually | Agent creates branch + opens Pull Request |
| **~2-4 hours** | **< 15 minutes** |

---

## ✨ Key Features

- 🤖 **AI-Powered Code Synthesis** — Uses Google Gemini 2.5 Flash to generate exact, context-aware code patches in structured JSON format
- 🔍 **Dynamic RAG (Retrieval-Augmented Generation)** — Scans live repo files at runtime to ground the AI in actual code, not hallucinations
- 🔐 **Zero-Trust Security** — AES-encrypted credential storage per tenant; HMAC-verified Jira webhooks; JWT-authenticated API
- 🐳 **Docker Sandbox Verification** — AI-generated patches are tested in ephemeral containers before any PR is created
- 🔄 **Full Jira ↔ GitHub Loop** — Ingests Jira webhooks, clones GitHub repos, creates branches, commits patches, opens PRs, and writes back to Jira
- 📡 **Real-Time Logs via WebSocket** — Live agent progress streamed directly to the Mission Control dashboard
- 👥 **Multi-Tenant Architecture** — Per-user encrypted credential isolation; each user connects their own GitHub, Gemini, and Jira accounts
- 🎨 **Glassmorphism Mission Control UI** — Premium React dashboard with live status indicators, diff viewer, and agent log stream

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        BUGFORGE PIPELINE                        │
│                                                                 │
│  Jira Webhook ──► FastAPI Backend ──► BugForgeAgent             │
│                        │                    │                   │
│                        │         ┌──────────▼──────────┐       │
│                        │         │  1. Clone Repo       │       │
│                        │         │     (GitHub PAT)     │       │
│                        │         └──────────┬──────────┘       │
│                        │                    │                   │
│                        │         ┌──────────▼──────────┐       │
│                        │         │  2. RAG File Scan    │       │
│                        │         │   (Dynamic Grep)     │       │
│                        │         └──────────┬──────────┘       │
│                        │                    │                   │
│                        │         ┌──────────▼──────────┐       │
│                        │         │  3. Gemini Synthesis │       │
│                        │         │  (2.5 Flash + JSON)  │       │
│                        │         └──────────┬──────────┘       │
│                        │                    │                   │
│                        │         ┌──────────▼──────────┐       │
│                        │         │  4. Docker Sandbox   │       │
│                        │         │    (pytest verify)   │       │
│                        │         └──────────┬──────────┘       │
│                        │                    │                   │
│                        │         ┌──────────▼──────────┐       │
│                        │         │  5. Open GitHub PR  │       │
│                        │         │  + Jira Write-back   │       │
│                        │         └─────────────────────┘       │
│                                                                 │
│  React Dashboard ◄──── WebSocket ──── Real-Time Log Stream      │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

**Tech Stack:** Python, FastAPI, PostgreSQL, SQLAlchemy, Google Gemini API, JWT, React.js, Tailwind CSS, REST API, WebSockets

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | Python 3.9+, FastAPI | REST API + WebSocket server |
| **AI Engine** | Google Gemini 2.5 Flash | Code synthesis & patch generation |
| **Database** | PostgreSQL + SQLAlchemy | Multi-tenant data & credential storage |
| **Auth** | JWT, OAuth2, bcrypt, python-jose | Secure user authentication |
| **Security** | AES Encryption (cryptography) | Zero-trust secret storage |
| **Integrations** | GitHub API, Jira REST API | Repository & ticket management |
| **Sandbox** | Docker + pytest | Patch verification before PR |
| **Frontend** | React 19, React Router v7 | SPA Mission Control dashboard |
| **Styling** | Tailwind CSS v3, lucide-react | Glassmorphism UI design |
| **Real-time** | WebSockets | Live agent log streaming |

---

## 📋 Prerequisites

Before running BugForge locally, ensure you have:

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.9+ | Backend runtime |
| Node.js + npm | v16+ | Frontend tooling |
| PostgreSQL | 14+ | Primary database |
| Docker Desktop | Latest | Sandbox verification |
| Git | Any | Repository operations |

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/shrey-ran/bugforge.git
cd bugforge
```

### 2. Backend Setup

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# Install all dependencies
pip install fastapi uvicorn sqlalchemy passlib bcrypt python-multipart \
  python-jose PyGithub GitPython google-genai docker requests \
  cryptography python-dotenv psycopg2-binary
```

### 3. Environment Configuration

Create a `.env` file in the project root:

```env
# Database
POSTGRES_URL=postgresql://bugforge:bugforge@localhost:5433/jira_bridge

# Authentication
JWT_SECRET_KEY=your-super-secret-jwt-key-here

# AI Engine
GEMINI_API_KEY=your-gemini-api-key-from-aistudio.google.com

# GitHub Integration
GITHUB_CLIENT_ID=your-github-oauth-app-client-id
GITHUB_CLIENT_SECRET=your-github-oauth-app-client-secret

# Jira Integration
JIRA_WEBHOOK_SECRET=your-jira-webhook-hmac-secret
```

### 4. Start the Backend

```bash
source venv/bin/activate
uvicorn app.main:app --reload
```

> Backend runs at **http://localhost:8000**
> API docs available at **http://localhost:8000/docs**

### 5. Start the Frontend

Open a new terminal:

```bash
cd frontend
npm install
npm start
```

> Frontend runs at **http://localhost:3000**

---

## ⚙️ Configuration & First Run

1. **Sign Up** — Go to `http://localhost:3000/auth` and create a local account

2. **Configure Settings** — Navigate to **Settings** and provide:
   - **GitHub PAT** — Classic Personal Access Token with `repo` scope (for cloning & PR creation)
   - **Target Repository URL** — The HTTPS URL of the repo BugForge will fix (e.g., `https://github.com/your-org/your-repo.git`)
   - **Gemini API Key** — Free key from [Google AI Studio](https://aistudio.google.com)

3. **Trigger the Pipeline** — Go to **Dashboard** → click **"Trigger Webhook"** → input your bug summary and description → hit **Transmit**

---

## 🔄 How the Pipeline Works

```
Step 1 ► Jira webhook received (or manually triggered from dashboard)
Step 2 ► Agent authenticates with GitHub PAT and clones target repo to /tmp
Step 3 ► Dynamic RAG scan — grep-based keyword extraction against all repo files
Step 4 ► Top relevant files sent as context to Gemini 2.5 Flash
Step 5 ► Gemini returns a strict JSON patch: { file, old_code, new_code, reasoning }
Step 6 ► Docker sandbox mounts repo, applies patch, runs pytest
Step 7 ► If tests pass → Agent creates a branch, commits fix, opens GitHub PR
Step 8 ► Jira ticket updated to "In Review" with PR link
Step 9 ► Developer reviews the diff on the BugForge dashboard
```

All steps stream live logs to the UI via WebSocket in real-time.

---

## 📁 Project Structure

```
bugforge/
├── app/                        # FastAPI Backend
│   ├── main.py                 # API routes, WebSocket, webhook handler
│   ├── agent.py                # Core BugForgeAgent — RAG + Gemini + PR logic
│   ├── auth.py                 # JWT auth, OAuth2, user registration/login
│   ├── database.py             # SQLAlchemy models (User, BugTicket, UserSettings)
│   ├── crypto.py               # AES encryption/decryption for stored secrets
│   ├── sandbox.py              # Docker sandbox — patch application + pytest
│   ├── synthesis.py            # Gemini prompt construction & response parsing
│   ├── grounding.py            # RAG file retrieval & codebase scanning
│   ├── github_integration.py   # GitHub PR creation & branch management
│   ├── github_auth.py          # GitHub OAuth flow
│   ├── jira_client.py          # Jira REST API client & webhook verification
│   └── secrets.py              # Secret management (env + GCP Secret Manager)
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── App.js              # Root app with React Router
│   │   ├── pages/
│   │   │   ├── Dashboard.js    # Mission Control — agent logs, diff viewer
│   │   │   ├── Settings.js     # Credential configuration UI
│   │   │   ├── Auth.js         # Login / Sign up
│   │   │   └── Home.js         # Landing page
│   │   └── index.css           # Global Tailwind styles
│   └── package.json
│
├── memory-bank/                # Project documentation
│   ├── prd.md                  # Product Requirements Document
│   ├── design.md               # UI/UX design specs
│   ├── progress.md             # Development progress log
│   └── todo.md                 # Task backlog
│
├── .env                        # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| `POST` | `/register` | Create new user account | Public |
| `POST` | `/login` | Authenticate and get JWT token | Public |
| `GET` | `/me` | Get current user info | JWT |
| `POST` | `/webhook/jira` | Receive Jira issue webhook | HMAC |
| `POST` | `/trigger` | Manually trigger bug fix pipeline | JWT |
| `GET` | `/tickets` | List all bug tickets | JWT |
| `GET` | `/tickets/{id}` | Get specific ticket with logs | JWT |
| `POST` | `/settings` | Save encrypted user credentials | JWT |
| `GET` | `/settings` | Get current settings (masked) | JWT |
| `WS` | `/ws/{ticket_id}` | WebSocket for live agent logs | JWT |
| `GET` | `/auth/github` | Initiate GitHub OAuth flow | Public |

---

## 🗺️ Roadmap

### ✅ Completed
- [x] PostgreSQL multi-tenant schema with per-user credential isolation
- [x] AES-encrypted secret storage (`app/crypto.py`)
- [x] HMAC-verified Jira webhook ingestion
- [x] Secure GitHub repo cloning via user PAT
- [x] Dynamic RAG codebase scanning (grep-based keyword extraction)
- [x] Gemini 2.5 Flash single-shot synthesis with JSON patch output
- [x] Docker sandbox patch verification
- [x] GitHub PR creation via PyGithub
- [x] React Mission Control dashboard with live WebSocket log stream
- [x] JWT auth system with bcrypt password hashing
- [x] Settings UI with masked credential display

### 🔜 In Progress
- [ ] Google Cloud Vertex AI RAG corpus integration (replace local grep)
- [ ] Jira OAuth 2.0 write-back (auto-move tickets to "In Review")
- [ ] Side-by-side diff viewer on dashboard
- [ ] Multi-file patch support (single Gemini call, multiple file edits)

### 🔭 Future
- [ ] Kubernetes deployment for horizontally scaled Docker sandboxes
- [ ] Support for JavaScript/TypeScript codebases (ESLint + Jest sandbox)
- [ ] Slack/Teams notification on PR creation
- [ ] Analytics dashboard (MTPR metrics, fix success rate)

---

## 🔒 Security

BugForge is built with security-first principles:

- **No credential plaintext storage** — All API keys encrypted with AES-256 before DB write
- **HMAC webhook verification** — Every Jira webhook verified against per-tenant secret
- **JWT expiry** — Tokens expire after 30 minutes
- **bcrypt hashing** — All passwords hashed with bcrypt (cost factor 12)
- **Isolated sandboxes** — AI-generated code only runs inside ephemeral Docker containers, never on the host
- **`.gitignore` enforced** — `.env`, `venv/`, and all secrets excluded from version control

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'feat: add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">
Built with ❤️ by <a href="https://github.com/shrey-ran">shrey-ran</a>
</div>

## Core Architecture
- **Frontend**: React (Create React App), Tailwind CSS (Premium Light "Glassmorphism" UI), React Router
- **Backend API**: FastAPI (Python 3.9+), Uvicorn, SQLAlchemy (SQLite/PostgreSQL)
- **AI Engine**: Google Gemini 1.5 Pro / Flash (via `google-genai`)
- **Isolation/Testing**: Docker (Ephemeral Pytest evaluation environments)
- **Integrations**: GitHub API (PyGithub), Atlassian Jira Webhooks & REST API

## Prerequisites

Before running BugForge locally, ensure you have the following installed on your machine:
1. **Python 3.9+**
2. **Node.js (v16+) and npm**
3. **Docker Desktop** (required for the Sandbox Verification Phase)
4. **Git**

## Local Quickstart Guide

### 1. Backend Setup

Open a terminal and clone the repository:
```bash
git clone https://github.com/your-username/bugforge.git
cd bugforge
```

Create a virtual environment and install the Python dependencies:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install core dependencies
pip install fastapi uvicorn sqlalchemy passlib bcrypt python-multipart python-jose PyGithub GitPython google-genai docker requests cryptography python-dotenv
```

Start the FastAPI application (**you must activate the venv every time you open a new terminal**):
```bash
source venv/bin/activate
uvicorn app.main:app --reload
```
The backend will launch at `http://localhost:8000`. It will automatically generate a local `jira_bridge.db` SQLite database file.

### 2. Frontend Setup

Open a *new* terminal tab and navigate to the frontend directory:
```bash
cd frontend
npm install
npm start
```
The React development server will start, and the luxury BugForge Mission Control dashboard will open at `http://localhost:3000`.

## Configuration & Usage

Once both servers are running, follow these steps to use the platform:

1. **Dashboard Login:**
   Go to `http://localhost:3000/auth` and sign up for a new local account.

2. **Configure Tenant Settings:**
   Navigate into the **Settings** view from the top-right menu. You **must** provide three critical API keys to unlock the Agent architecture:
   * **GitHub PAT**: A classic Personal Access Token with the `repo` scope. This allows BugForge to clone your specific repository, create branches, and open Pull Requests.
   * **Target Repository URL:** The HTTPS link to the Git repo you want the AI to fix (e.g., `https://github.com/your-org/your-repo.git`).
   * **Gemini API Key:** Generate a free API key from Google AI Studio (`aistudio.google.com`) to power the code synthesis engine.

3. **Trigger the Pipeline:**
   Return to the **Dashboard** and hit the **"Trigger Webhook"** button. 
   Input the bug summary and description representing the issue in your codebase. Hit transmit!

### What Happens Under the Hood?
1. The backend receives the mock (or live) Jira webhook.
2. The UI switches to `Analyzing` status.
3. The Agent physically runs a `git clone` on your configured `Target Repository URL` into memory. 
4. The system executes a localized, dynamic RAG (Retrieval-Augmented Generation) scan across your codebase to isolate the Python/JS files relevant to your bug description.
5. The extracted codebase context is beamed to **Gemini 2.5 Flash**, which synthesizes a strict JSON patch diff.
6. The app spins up an ephemeral **Docker Sandbox**, mounts the repo and diff, and executes `pytest`.
7. Once verified, the Python application uses your GitHub PAT to construct a branch and officially open the Pull Request against your target repository.

## Live Production Deployment Notes

This MVP defaults to local processing. For a true public SaaS deployment, the following architecture bottlenecks must be scaled out:
* **The Webhook Layer**: Open a secure tunnel (e.g., `ngrok http 8000`) and configure your Atlassian Jira workspace to send `Issue Created` payloads to your public URL.
* **The DB Layer**: Swap the local `sqlite` URI in `app/database.py` with an authenticated Google Cloud SQL Postgres connection string.
* **The RAG Layer**: Replace the local python directory scan algorithm with Google Cloud `aiplatform` to embed the repository into a high-capacity Vector Database.
* **The Docker Layer**: Deploy the Sandbox logic onto a Kubernetes cluster (GKE) so that ephemeral test containers spin up in isolated VPCs rather than leveraging the local development hardware mapping.
