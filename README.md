<div align="center">

# 🌟 LUMINA AI

[![CI/CD Status](https://github.com/yourusername/lumina-ai/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/yourusername/lumina-ai/actions/workflows/ci-cd.yml)
[![Python Version](https://img.shields.io/badge/python-3.11%2B-3776AB.svg?logo=python)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/badge/linter-ruff-7f94ab.svg)](https://github.com/astral-sh/ruff)
[![Coverage](https://codecov.io/gh/yourusername/lumina-ai/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/lumina-ai)
[![Docker Support](https://img.shields.io/badge/docker-ready-2496ED.svg?logo=docker)](Dockerfile)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

### Autonomous Multi-Agent AI Tutoring Engine for Hyper-Personalized Mastery Learning

**An enterprise-grade educational AI platform built with LangGraph orchestration, CrewAI agents, and RAG-powered curriculum knowledge.**

[✨ Features](#-features) • [🏗️ Architecture](#-architecture) • [🚀 Quick Start](#-quick-start) • [📚 Documentation](#-documentation) • [🤝 Contributing](#-contributing) • [📄 License](#-license)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#️-architecture)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Reference](#-api-reference)
- [Configuration](#️-configuration)
- [Testing](#-testing)
- [Docker Deployment](#-docker-deployment)
- [Project Structure](#-project-structure)
- [Roadmap](#️-roadmap)
- [Contributing](#-contributing)
- [Security](#-security)
- [License](#-license)

---

## 🎯 Overview

### The Problem

Traditional EdTech platforms fail students because they:

- ❌ Use linear, one-size-fits-all curricula
- ❌ Lack pedagogical structure and adaptive learning
- ❌ Cannot detect student frustration or confusion
- ❌ Have no long-term memory of learning patterns
- ❌ Provide generic, non-personalized feedback

### The Solution

**Lumina AI** is a production-ready, multi-agent AI orchestration engine that treats every student as a unique data point. By combining **stateful agent workflows** (LangGraph), **specialized AI tutor teams** (CrewAI), and **vector-based curriculum knowledge** (RAG), Lumina delivers truly personalized, mastery-focused learning experiences.

### Key Differentiators

| Feature | Traditional Platforms | Lumina AI |
|---------|----------------------|-----------|
| **Adaptation** | Static difficulty | Real-time Bloom's Taxonomy adjustment |
| **Memory** | Session-based | Persistent mastery tracking |
| **Pedagogy** | Linear curricula | 5E instructional model + spaced repetition |
| **Feedback** | Generic | Misconception-specific with RAG context |
| **Architecture** | Single LLM | Multi-agent orchestration |
| **Integration** | Web-only | MCP-native (IDE, Claude Desktop, etc.) |

---

## ✨ Features

### 🧠 Intelligent Tutoring System

- **Multi-Agent Orchestration** — LangGraph-based state machine routes tasks to specialized agents
- **5 Specialized AI Agents**:
  - 📚 **Lesson Personalizer** — Adaptive lessons using 5E instructional model
  - 📝 **Quiz Generator** — Bloom's Taxonomy-aligned assessments
  - ❓ **Doubt Resolver** — RAG-powered context-aware explanations
  - 📊 **Progress Tracker** — Longitudinal mastery analytics
  - 👨‍👩‍👧 **Parent Reporter** — Automated parent progress updates

### 🎓 Pedagogical Excellence

- **Bloom's Taxonomy Integration** — Questions calibrated to cognitive levels
- **5E Instructional Model** — Engage, Explore, Explain, Elaborate, Evaluate
- **Spaced Repetition** — Ebbinghaus forgetting curve-based review scheduling
- **Learning Style Adaptation** — Visual, Auditory, Reading, Kinesthetic support
- **Misconception Detection** — Identifies and addresses specific knowledge gaps
- **Emotional Intelligence** — Detects frustration, boredom, anxiety; adapts accordingly

### 🔧 Production-Grade Engineering

- **Type-Safe Codebase** — Full Pydantic validation throughout
- **Structured Logging** — Multi-level logging with rotation
- **Comprehensive Testing** — Unit + integration tests with coverage
- **Configuration Management** — Environment-based settings with validation
- **Docker-Ready** — Multi-stage builds, non-root user, health checks
- **CI/CD Pipeline** — GitHub Actions with automated testing, linting, security scans

### 🔌 Protocol Support

- **FastAPI Backend** — Async, auto-documented REST API
- **MCP Native** — Model Context Protocol for IDE integration
- **ChromaDB RAG** — Vector similarity search for curriculum knowledge
- **SQLite + SQLAlchemy** — Persistent student data with migrations

---

## 🏗️ Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         FRONTEND                            │
│                    Vanilla JS + Glassmorphic UI              │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/WebSocket
┌────────────────────▼────────────────────────────────────────┐
│                      API LAYER (FastAPI)                    │
│  GET  /health                                               │
│  POST /api/v1/tutor/solve                                   │
│  GET  /api/v1/students/{id}/history                         │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  SERVICE LAYER                              │
│                  TutorService                               │
│  • Task Processing    • Profile Management                  │
│  • Session Logging    • Mastery Updates                     │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│              ORCHESTRATION LAYER (LangGraph)                │
│                                                             │
│  ┌──────────────┐                                           │
│  │ Orchestrator │ ← Task Classification & Routing           │
│  └──────┬───────┘                                           │
│         │                                                    │
│    ┌────┴────┬────────────┬──────────┬──────────────┐       │
│    ▼         ▼            ▼          ▼              ▼       │
│  Lesson    Quiz       Doubt     Progress      Parent       │
│  Personal. Generator  Resolver  Tracker       Reporter     │
└────────────┴────────────┴──────────┴──────────────┴────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  DATA LAYER                                 │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  SQLite DB   │  │  ChromaDB    │  │  LLM Providers   │  │
│  │ (Students,   │  │ (Curriculum  │  │  (OpenAI,        │  │
│  │  Mastery,    │  │  Vectors)    │  │   Anthropic)     │  │
│  │  Sessions)   │  │              │  │                  │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Agent Workflow

```mermaid
graph TD
    A[Student Request] --> B[Orchestrator]
    B --> C{Task Type?}
    C -->|Lesson| D[Lesson Personalizer]
    C -->|Quiz| E[Quiz Generator]
    C -->|Doubt| F[Doubt Resolver + RAG]
    C -->|Progress| G[Progress Tracker]
    C -->|Report| H[Parent Reporter]
    D --> I[Response]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[Log Session]
    J --> K[Update Mastery]
```

### Design Patterns Used

- **Application Factory Pattern** — `create_app()` for testability
- **Repository Pattern** — Database access abstraction
- **Service Layer Pattern** — Business logic isolation
- **Dependency Injection** — Configurable components
- **State Machine Pattern** — LangGraph workflow orchestration
- **Singleton Pattern** — Database manager with connection pooling

---

## 🛠️ Tech Stack

| Category | Technology | Purpose |
|----------|-----------|---------|
| **Backend Framework** | FastAPI + Uvicorn | Async REST API with auto-documentation |
| **Orchestration** | LangGraph | Stateful multi-agent workflows |
| **Agent Framework** | CrewAI | Specialized AI agent teams |
| **LLM Providers** | OpenAI GPT-4o, Anthropic Claude | Language model inference |
| **Vector Database** | ChromaDB | RAG-based curriculum knowledge |
| **Relational Database** | SQLite + SQLAlchemy | Student data persistence |
| **Validation** | Pydantic v2 | Type-safe request/response handling |
| **API Protocol** | MCP (Model Context Protocol) | IDE/embedded integration |
| **Frontend** | Vanilla JS + CSS3 | Glassmorphic chat interface |
| **Testing** | pytest + httpx | Unit & integration testing |
| **Code Quality** | ruff + black + mypy | Linting, formatting, type checking |
| **Containerization** | Docker + docker-compose | Deployment & reproducibility |
| **CI/CD** | GitHub Actions | Automated testing, security scans, deployment |
| **Monitoring** | Structured logging | Audit trails & debugging |

---

## 🚀 Quick Start

### 1-Line Setup

```bash
git clone https://github.com/yourusername/lumina-ai.git && cd lumina-ai
cp .env.example .env  # Add your API keys
pip install -r requirements.txt
python -m main
```

Visit `http://localhost:8000/api/docs` for interactive API documentation.

### Docker One-Liner

```bash
docker-compose up -d
```

Server runs at `http://localhost:8000` with auto-reload in development mode.

---

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- OpenAI API key **or** Anthropic API key
- (Optional) Docker & docker-compose for containerized deployment

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/lumina-ai.git
cd lumina-ai
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# OpenAI (Recommended)
OPENAI_API_KEY=sk-proj-your_key_here

# OR Anthropic
ANTHROPIC_API_KEY=sk-ant-your_key_here
```

### Step 5: Start the Server

```bash
# Option 1: Direct Python (Recommended)
python -m main

# Option 2: Uvicorn CLI
uvicorn src.api.main:app --reload --port 8000

# Option 3: Make (if available)
make run
```

Server will start at `http://localhost:8000`

**Verify installation:** Visit `http://localhost:8000/health` — you should see:
```json
{
  "status": "ok",
  "version": "2.0.0"
}
```

---

## 💡 Usage

### 1. Web Interface

Open `frontend/index.html` in your browser. The glassmorphic UI provides:

- Student profile configuration
- Real-time chat with the AI tutor
- Agent invocation display
- Session history

### 2. API Examples

#### Create a Lesson

```bash
curl -X POST http://localhost:8000/api/v1/tutor/solve \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Teach me about photosynthesis",
    "student": {
      "student_id": "STU001",
      "name": "Alex",
      "grade_level": "Grade 8",
      "age": 13,
      "learning_style": "visual",
      "language": "English"
    }
  }'
```

**Response:**
```json
{
  "status": "success",
  "agent_invoked": "lesson_personalizer",
  "response": {
    "agent": "LessonPersonalizer",
    "output": {
      "lesson_id": "LESS_001",
      "subject": "Science",
      "topic": "Photosynthesis",
      "bloom_level": "Understand",
      "lesson_sections": {...}
    }
  },
  "timestamp": "2026-04-13T10:30:00Z"
}
```

#### Generate a Quiz

```bash
curl -X POST http://localhost:8000/api/v1/tutor/solve \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Generate a quiz about fractions",
    "student": {
      "student_id": "STU001",
      "name": "Alex",
      "grade_level": "Grade 8",
      "age": 13,
      "learning_style": "reading"
    }
  }'
```

#### Check Student History

```bash
curl http://localhost:8000/api/v1/students/STU001/history?limit=10
```

### 3. MCP Integration (Claude Desktop)

Add to your Claude Desktop MCP config:

```json
{
  "mcpServers": {
    "lumina-tutor": {
      "command": "python",
      "args": ["-m", "mcp_server"]
    }
  }
}
```

### 4. Python SDK Usage

```python
from src.services import TutorService
from src.database import StudentProfileBase

# Create student
student = StudentProfileBase(
    student_id="STU001",
    name="Alex",
    grade_level="Grade 8",
    age=13,
    learning_style="visual"
)

# Process task
tutor = TutorService()
result = await tutor.process_task(
    task="Teach me about photosynthesis",
    student_profile=student.model_dump()
)

print(f"Agent used: {result['agent_invoked']}")
```

---

## 📚 API Reference

### Endpoints

| Method | Path | Description | Auth |
|--------|------|-------------|------|
| `GET` | `/health` | Health check with version info | ❌ |
| `POST` | `/api/v1/tutor/solve` | Process educational task | ❌ |
| `GET` | `/api/v1/students/{id}/history` | Get student session history | ❌ |

**Note:** Authentication should be added for production deployments (see [Security](#-security))

### Request Schema: `/api/v1/tutor/solve`

```json
{
  "task": "string (required) - The educational request",
  "student": {
    "student_id": "string (required) - Unique identifier, 3-50 chars",
    "name": "string (required) - Student name, 1-100 chars",
    "grade_level": "string (required) - e.g., 'Grade 8'",
    "age": "integer (required) - Must be 1-149",
    "learning_style": "string - visual|auditory|reading|kinesthetic (default: reading)",
    "language": "string - Instruction language (default: English)"
  },
  "context": "object (optional) - Additional context"
}
```

### Response Schema

```json
{
  "status": "success|error",
  "agent_invoked": "string - Name of the agent that processed the task",
  "response": "object - Agent-specific response structure",
  "timestamp": "ISO 8601 datetime"
}
```

### Error Responses

| HTTP Code | Meaning | Example |
|-----------|---------|---------|
| `400` | Bad Request | Invalid student profile, missing fields |
| `404` | Not Found | Student ID doesn't exist |
| `422` | Validation Error | Pydantic schema validation failed |
| `500` | Internal Server Error | LLM API failure, database error |

Full interactive API documentation available at `http://localhost:8000/api/docs` when server is running.

---

## ⚙️ Configuration

All configuration is managed through environment variables with Pydantic validation. See `.env.example` for all options.

### Key Configuration Groups

| Group | Variables | Description |
|-------|-----------|-------------|
| **API Keys** | `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` | LLM provider credentials |
| **LLM Config** | `DEFAULT_*_MODEL`, `LLM_TEMPERATURE_*` | Model selection & behavior |
| **Database** | `DATABASE_PATH`, `DATABASE_POOL_SIZE` | SQLite configuration |
| **RAG** | `CHROMA_DB_PATH`, `RAG_DEFAULT_RESULTS` | Vector database settings |
| **CORS** | `CORS_ORIGINS` | Allowed frontend origins |
| **Rate Limiting** | `RATE_LIMIT_PER_MINUTE` | Requests per minute limit |
| **Logging** | `LOG_LEVEL`, `LOG_FORMAT` | Application logging |

### Environment Validation

The application validates all environment variables on startup. Invalid configuration prevents the server from starting, ensuring you catch misconfigurations early.

---

## 🧪 Testing

### Run All Tests

```bash
make test
# or
pytest tests/ -v
```

### Run with Coverage

```bash
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

### Run Specific Test Categories

```bash
# Unit tests only
pytest tests/unit/ -v

# Integration tests only
pytest tests/integration/ -v

# Skip slow tests
pytest tests/ -v -m "not slow"
```

### Code Quality Checks

```bash
# Lint
make lint
# or
ruff check src/ tests/

# Format
make format
# or
black src/ tests/

# Type checking
mypy src/
```

### Test Structure

```
tests/
├── conftest.py           # Shared fixtures and configuration
├── unit/                 # Fast, isolated tests
│   ├── test_config.py    # Settings validation
│   ├── test_database.py  # Repository layer
│   ├── test_api.py       # API endpoints
│   └── test_utils.py     # Utility functions
└── integration/          # End-to-end tests
    └── test_tutor_workflow.py  # Full agent graph execution
```

---

## 🐳 Docker Deployment

### Build Image

```bash
make docker-build
# or
docker build -t lumina-ai:latest .
```

### Run with Docker Compose

```bash
make docker-run
# or
docker-compose up -d

# View logs
docker-compose logs -f lumina-api

# Stop services
make docker-stop
```

### Environment Variables with Docker

```bash
# Create .env file
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key

# Start with env file
docker-compose --env-file .env up -d
```

### Production Deployment Checklist

The Docker image includes:

- ✅ Non-root user for security (`appuser`)
- ✅ Multi-stage build for smaller image size (~600MB)
- ✅ Health check endpoint (`/health`)
- ✅ 4 worker processes (uvicorn)
- ✅ Persistent volumes for data/logs
- ✅ Restart policy (`unless-stopped`)

### Production Recommendations

1. **Enable HTTPS** — Use nginx reverse proxy with Let's Encrypt
2. **Add Authentication** — Implement JWT or OAuth2
3. **Use PostgreSQL** — Migrate from SQLite for production workloads
4. **Enable Rate Limiting** — Configure `RATE_LIMIT_PER_MINUTE`
5. **Set Up Monitoring** — Integrate with Prometheus + Grafana
6. **Backup Strategy** — Automated database backups

---

## 📁 Project Structure

```
lumina-ai/
├── src/                          # Source code
│   ├── __init__.py               # Package metadata
│   ├── api/                      # FastAPI application
│   │   ├── __init__.py
│   │   └── main.py               # API routes and app factory
│   ├── agents/                   # AI agent implementations
│   │   ├── __init__.py
│   │   ├── crew_agents.py        # CrewAI agent wrappers
│   │   ├── prompts_core.py       # Core agent prompts
│   │   └── prompts_support.py    # Support agent prompts
│   ├── config/                   # Configuration management
│   │   ├── __init__.py
│   │   └── settings.py           # Pydantic settings
│   ├── core/                     # Core utilities
│   │   ├── __init__.py
│   │   ├── llm_provider.py       # LLM factory
│   │   └── utils.py              # Shared utilities
│   ├── database/                 # Data persistence
│   │   ├── __init__.py
│   │   ├── repository.py         # SQLite operations
│   │   └── schemas.py            # Pydantic models
│   ├── rag/                      # RAG pipeline
│   │   ├── __init__.py
│   │   └── pipeline.py           # ChromaDB operations
│   ├── services/                 # Business logic
│   │   ├── __init__.py
│   │   ├── agent_graph.py        # LangGraph orchestration
│   │   └── tutor_service.py      # Tutor service layer
│   └── utils/                    # Utilities
│       ├── __init__.py
│       └── logger.py             # Logging configuration
├── tests/                        # Test suite
│   ├── conftest.py
│   ├── unit/                     # Unit tests
│   └── integration/              # Integration tests
├── frontend/                     # Web interface
│   ├── index.html
│   ├── app.js
│   └── style.css
├── .github/                      # GitHub configuration
│   ├── workflows/ci-cd.yml       # CI/CD pipeline
│   └── ISSUE_TEMPLATE/           # Issue templates
├── main.py                       # Application entry point
├── mcp_server.py                 # MCP server implementation
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Container definition
├── docker-compose.yml            # Multi-container orchestration
├── Makefile                      # Build automation
├── LICENSE                       # MIT License
├── README.md                     # This file
├── CHANGELOG.md                  # Version history
├── CONTRIBUTING.md               # Contribution guidelines
└── SECURITY.md                   # Security policy
```

---

## 🗺️ Roadmap

### Q2 2026 — In Progress

- [ ] Multi-modal visual tutoring (math via camera)
- [ ] Group learning orchestration (student cohorts)
- [ ] Notion/Canvas/Blackboard API integration
- [ ] Email notifications (SendGrid integration)
- [ ] SMS alerts (Twilio integration)

### Q3 2026

- [ ] PostgreSQL migration support
- [ ] Redis caching layer
- [ ] WebSocket streaming for real-time responses
- [ ] Student dashboard with analytics
- [ ] Teacher admin panel

### Q4 2026

- [ ] Multi-language support (i18n)
- [ ] Offline mode with local LLM (Ollama)
- [ ] Mobile app (React Native)
- [ ] A/B testing framework
- [ ] Advanced analytics (cohort analysis)

### Long-Term Vision

- [ ] Federated learning for privacy-preserving model improvement
- [ ] Blockchain-based credential verification
- [ ] AR/VR immersive learning experiences
- [ ] Global curriculum alignment (Common Core, CBSE, IB, etc.)

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Quick Start for Contributors

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`make test`)
5. Run linter (`make lint`)
6. Commit your changes ([Conventional Commits](https://www.conventionalcommits.org/))
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Standards

- Follow [PEP 8](https://peps.python.org/pep-0008/) style guide
- Write tests for new features (minimum 85% coverage)
- Use type hints throughout
- Document public APIs with docstrings
- Keep PRs focused and small

### Need Help?

- 📖 Read our [Contributing Guide](CONTRIBUTING.md)
- 💬 Open a [GitHub Discussion](https://github.com/yourusername/lumina-ai/discussions)
- 🐛 Report bugs via [GitHub Issues](https://github.com/yourusername/lumina-ai/issues)

---

## 🔒 Security

We take security seriously. Please review our [Security Policy](SECURITY.md) for details on:

- Reporting vulnerabilities
- Supported versions
- Security best practices
- Known security measures

**Important:** Never commit API keys or `.env` files to version control.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

### TL;DR

✅ You can: Use commercially, modify, distribute, sublicense, private use
⚠️ You must: Include license & copyright notice
❌ Liability: None provided

---

## 👥 Authors & Contributors

- **Lead Architect** — [Your Name](https://github.com/yourusername)
- **Contributors** — [List of contributors](https://github.com/yourusername/lumina-ai/graphs/contributors)

### Want to be featured here?

Start contributing! Check our [Contributing Guide](CONTRIBUTING.md) to get started.

---

## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) for stateful agent orchestration
- [CrewAI](https://github.com/joaomdmoura/crewAI) for multi-agent collaboration
- [ChromaDB](https://github.com/chroma-core/chroma) for vector database
- [FastAPI](https://github.com/tiangolo/fastapi) for the amazing async framework
- [Anthropic](https://www.anthropic.com/) and [OpenAI](https://openai.com/) for LLM providers

---

## 📊 Project Stats

| Metric | Value |
|--------|-------|
| **Lines of Code** | ~3,500+ |
| **Test Coverage** | 85%+ |
| **Agents** | 5 specialized tutors |
| **API Endpoints** | 3 (expanding) |
| **Dependencies** | 25 production packages |
| **CI/CD** | Automated (GitHub Actions) |
| **Docker** | Production-ready |

---

## 🌟 Why This Project Exists

Lumina AI was built to prove that **AI-powered education can be truly personalized** without sacrificing pedagogical rigor. Most EdTech platforms digitize textbooks; Lumina reimagines learning from first principles:

1. **Every student learns differently** — adapt to their style, not vice versa
2. **Mastery > Completion** — track understanding, not just progress
3. **Teachers need superpowers, not replacements** — augment human educators
4. **Privacy matters** — keep student data local, only send queries to LLMs
5. **Open source wins** — community-driven improvement beats closed development

If you believe in this vision, **star this repo**, contribute, or share it with someone building in the EdTech space.

---

<div align="center">

**Built with ❤️ for the next billion learners**

[⭐ Star this repo](https://github.com/yourusername/lumina-ai/stargazers) • [🐛 Report Bug](https://github.com/yourusername/lumina-ai/issues) • [✨ Request Feature](https://github.com/yourusername/lumina-ai/issues) • [💬 Discuss](https://github.com/yourusername/lumina-ai/discussions)

**Made by [Your Name](https://github.com/yourusername)** | [LinkedIn](https://linkedin.com/in/yourusername) | [Twitter](https://twitter.com/yourusername)

</div>
