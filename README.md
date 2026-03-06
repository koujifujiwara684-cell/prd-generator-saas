# PRD Generator SaaS

AI-driven PRD (Product Requirement Document) full-process creation SaaS tool powered by LangGraph multi-agent workflow.

## 🚀 Features

- 🤖 **Multi-agent collaboration** for PRD generation
  - Requirement Analysis Agent
  - User Research Agent  
  - Competitor Analysis Agent
  - PRD Writer Agent
  - Orchestrator Agent (workflow coordination)
- 📊 **Real-time progress tracking** with visual indicators
- ✏️ **Online markdown editor** with live preview
- 📁 **Export functionality** (Markdown/PDF)
- 📁 **Project history management**
- 🚀 **Docker-based deployment** for easy setup

## 🛠️ Tech Stack

- **Backend**: FastAPI + LangGraph + SQLAlchemy
- **Frontend**: React 18 + TailwindCSS + Vite
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **AI/LLM**: LangChain + OpenAI GPT-4
- **Deployment**: Docker + docker-compose

## 📦 Quick Start

### Prerequisites

- Docker and docker-compose installed
- OpenAI API key

### 1. Clone and Setup

```bash
cd prd-generator-saas
cp backend/.env.example backend/.env
# Edit backend/.env and add your OPENAI_API_KEY
```

### 2. Start Services

```bash
docker-compose up --build
```

### 3. Access Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🏗️ Project Structure

```
prd-generator-saas/
├── docker-compose.yml              # Docker orchestration
├── Dockerfile.backend              # Backend container
├── Dockerfile.frontend             # Frontend container
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application
│   │   ├── config.py               # Configuration
│   │   ├── database.py             # Database setup
│   │   ├── models/
│   │   │   └── prd.py              # PRD project model
│   │   ├── api/
│   │   │   └── routes.py           # API endpoints
│   │   ├── agents/
│   │   │   ├── base_agent.py       # Base agent class
│   │   │   ├── orchestrator.py     # Workflow coordinator
│   │   │   ├── requirement_agent.py
│   │   │   ├── user_research_agent.py
│   │   │   ├── competitor_agent.py
│   │   │   └── prd_writer_agent.py
│   │   └── services/
│   │       └── prd_service.py      # Business logic
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── index.html
│   └── src/
│       ├── App.jsx                 # Main React component
│       ├── main.jsx                # Entry point
│       ├── index.css               # Styles
│       ├── components/
│       │   ├── ProjectForm.jsx
│       │   ├── ProgressView.jsx
│       │   ├── PRDEditor.jsx
│       │   └── ProjectList.jsx
│       └── api/
│           └── client.js           # API client
└── README.md
```

## 🤖 Multi-Agent Architecture

```
┌─────────────────────────────────────────┐
│           Orchestrator Agent            │
│         (协调调度中心工作流)              │
└─────────────────┬───────────────────────┘
                  │
      ┌───────────┼───────────┐
      │           │           │
      ▼           ▼           ▼
┌──────────┐ ┌──────────┐ ┌──────────┐
│需求分析  │ │用户研究  │ │竞品分析  │
│  Agent   │ │  Agent   │ │  Agent   │
└──────────┘ └──────────┘ └──────────┘
      │           │           │
      └───────────┼───────────┘
                  │
                  ▼
           ┌──────────┐
           │PRD 撰写   │
           │  Agent   │
           └──────────┘
```

### Agent Responsibilities

1. **Orchestrator Agent**: Coordinates the entire workflow using LangGraph state machine
2. **Requirement Analysis Agent**: Extracts functional and non-functional requirements
3. **User Research Agent**: Creates user personas and journey maps
4. **Competitor Analysis Agent**: Analyzes market landscape and competitors
5. **PRD Writer Agent**: Compiles all inputs into a comprehensive PRD document

## 📝 API Endpoints

### PRD Projects

- `POST /api/prd/projects` - Create new project
- `GET /api/prd/projects` - List all projects
- `GET /api/prd/projects/{id}` - Get project details
- `POST /api/prd/projects/{id}/generate` - Generate PRD with AI agents
- `PUT /api/prd/projects/{id}` - Update project
- `DELETE /api/prd/projects/{id}` - Delete project

### Health Check

- `GET /health` - Service health status
- `GET /` - API info

## 🔧 Configuration

### Environment Variables (backend/.env)

```bash
# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4-turbo-preview

# Database
DATABASE_URL=sqlite+aiosqlite:///./data/prd_generator.db

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8000
```

## 🚢 Production Deployment

### Using PostgreSQL

1. Update `docker-compose.yml`:
```yaml
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: prd_generator
      POSTGRES_USER: prduser
      POSTGRES_PASSWORD: secure_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  backend:
    environment:
      DATABASE_URL: postgresql+asyncpg://prduser:secure_password@db/prd_generator
```

2. Update `requirements.txt`:
```
asyncpg==0.29.0
```

### Docker Production Build

```bash
# Build optimized images
docker-compose -f docker-compose.prod.yml build

# Deploy with scaling
docker-compose up -d --scale backend=3
```

## 🧪 Development

### Backend Development

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development

```bash
cd frontend
npm install
npm run dev
```

## 📊 Development Priority

- ✅ **P0**: LangGraph multi-agent workflow (backend core)
- ✅ **P0**: FastAPI interfaces
- ✅ **P0**: Docker configuration
- ✅ **P1**: Basic frontend UI
- ⏳ **P2**: User system/payment (future)

## 🎯 Success Criteria

- ✅ `docker-compose up --build` starts all services
- ✅ Multi-agent workflow generates complete PRDs
- ✅ Web UI allows creating and viewing PRDs
- ✅ API documentation available at /docs
- ✅ Real-time progress tracking
- ✅ Markdown editor with export

## 📄 License

MIT

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

---

**Built with ❤️ using LangGraph, FastAPI, and React**
