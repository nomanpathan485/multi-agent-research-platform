# Multi-Agent AI Research Platform

An end-to-end AI research application that searches the web, extracts source content, generates structured research reports, and evaluates them using an LLM-based critic.

**[Live Demo](https://multi-agent-research-frontend-gamma.vercel.app/) · [GitHub Repository](https://github.com/nomanpathan485/multi-agent-research-platform) · [API Documentation](https://multi-agent-research-platform-6j89.onrender.com/docs)**

---

## Overview

The Multi-Agent AI Research Platform automates a research workflow through specialized AI components.

Users submit a research topic through a React interface. The backend searches the web, extracts relevant information from source pages, generates a structured report, and evaluates the result with a critic chain.

Research reports are stored in PostgreSQL and can be accessed later through the application's History and Saved sections.

## Features

- **Automated Web Research:** Searches the web for relevant information using Tavily.
- **Source Extraction:** Retrieves readable content from discovered URLs.
- **AI Report Generation:** Produces structured research reports using NVIDIA Nemotron.
- **AI Evaluation:** Uses a critic chain to assess reports, identify weaknesses, and provide a score.
- **Research History:** Stores and retrieves previously generated reports.
- **Saved Reports:** Allows users to save and revisit reports.
- **REST API:** FastAPI endpoints connect the frontend with the research workflow.
- **Persistent Database:** PostgreSQL stores research records.
- **Automated Testing:** Pytest and Ruff checks run through GitHub Actions.
- **Cloud Deployment:** Frontend and backend are deployed separately.

## Architecture

```text
                  USER
                    |
                    v
             REACT FRONTEND
                (Vercel)
                    |
                 REST API
                    |
                    v
             FASTAPI BACKEND
                (Render)
                    |
                    v
           RESEARCH WORKFLOW
                    |
          +---------+---------+
          |                   |
          v                   v
     SEARCH AGENT       SOURCE EXTRACTION
       (Tavily)        (Trafilatura / BS4)
          |                   |
          +---------+---------+
                    |
                    v
              WRITER CHAIN
             (NVIDIA Nemotron)
                    |
                    v
              CRITIC CHAIN
             (NVIDIA Nemotron)
                    |
                    v
             GENERATED REPORT
                    |
                    v
            POSTGRESQL DATABASE
                  (Neon)
                    |
                    v
          HISTORY / SAVED REPORTS
```

## Research Workflow

1. The user submits a research topic through the React frontend.
2. FastAPI receives the request and starts the research pipeline.
3. The search agent uses Tavily to find relevant web sources.
4. The pipeline extracts URLs and retrieves readable page content.
5. The writer chain combines search results and extracted content to generate a structured report.
6. The critic chain evaluates the report and returns a score, strengths, areas for improvement, and a verdict.
7. The report and critic evaluation are stored in PostgreSQL.
8. The API returns the results to the frontend.

The critic currently evaluates the report; it does not automatically rewrite it.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, Vite |
| Backend | Python, FastAPI |
| AI Orchestration | LangChain |
| LLM | NVIDIA Nemotron |
| Web Search | Tavily |
| Web Extraction | Trafilatura, BeautifulSoup, Requests |
| Database | PostgreSQL, Neon |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Containerization | Docker |
| Testing | Pytest |
| Code Quality | Ruff |
| CI | GitHub Actions |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |

## Project Structure

```text
multi-agent-research-platform/
│
├── app/
│   ├── db.py
│   └── models.py
│
├── frontend/
│   ├── src/
│   │   └── App.jsx
│   ├── package.json
│   └── ...
│
├── migrations/
│   ├── versions/
│   └── env.py
│
├── tests/
│   └── test_database.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── agents.py
├── api.py
├── database.py
├── pipeline.py
├── tools.py
├── Dockerfile
├── alembic.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js 22+
- npm
- Git
- PostgreSQL database
- NVIDIA API key
- Tavily API key

### 1. Clone the repository

```bash
git clone https://github.com/nomanpathan485/multi-agent-research-platform.git

cd multi-agent-research-platform
```

### 2. Backend setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_nvidia_api_key
TAVILY_API_KEY=your_tavily_api_key
DATABASE_URL=your_postgresql_connection_string
FRONTEND_URL=http://localhost:5173
```

Never commit your `.env` file or expose API keys publicly.

### 4. Run database migrations

```bash
alembic upgrade head
```

### 5. Start the backend

```bash
uvicorn api:app --reload
```

Backend:

`http://localhost:8000`

API documentation:

`http://localhost:8000/docs`

### 6. Frontend setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

For local development, configure the frontend API base URL in `frontend/src/App.jsx` to point to your local backend (`http://localhost:8000`).

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health response |
| POST | `/api/research` | Generate a research report |
| GET | `/api/history` | Retrieve research history |
| GET | `/api/saved` | Retrieve saved reports |
| PUT | `/api/save/{research_id}` | Toggle report saved status |

### Example: Generate Research

Request:

```json
{
  "topic": "How AI agents are transforming software development"
}
```

Endpoint:

```http
POST /api/research
```

The response includes the research ID, topic, generated report, critic evaluation, search results, and extracted content.

## Testing and Code Quality

Run automated tests:

```bash
python -m pytest -v
```

Run Ruff:

```bash
ruff check .
```

Build the frontend:

```bash
cd frontend
npm run build
```

GitHub Actions runs backend quality checks, tests, and frontend build validation on repository updates.

## Deployment

The application uses a separate frontend and backend deployment architecture.

| Component | Platform |
|---|---|
| React frontend | [Vercel](https://vercel.com/) |
| FastAPI backend | [Render](https://render.com/) |
| PostgreSQL database | [Neon](https://neon.tech/) |
| Source control and CI | [GitHub](https://github.com/nomanpathan485/multi-agent-research-platform) |

### Production URLs

- **Application:** https://multi-agent-research-frontend-gamma.vercel.app/
- **Backend:** https://multi-agent-research-platform-6j89.onrender.com/
- **API Documentation:** https://multi-agent-research-platform-6j89.onrender.com/docs

The backend uses the `FRONTEND_URL` environment variable to configure CORS for the deployed frontend.

## Future Improvements

- Add asynchronous research execution and background task processing.
- Improve source relevance and research quality evaluation.
- Add retries and more robust error handling for unavailable sources.
- Introduce report versioning and export options.
- Add authentication and user-specific research history.
- Implement observability, structured logging, and performance monitoring.

## Author

**Noman Pathan**

AI & Data Science | AI Engineering | Full-Stack AI Applications

[GitHub](https://github.com/nomanpathan485)

---

If you find this project interesting, consider giving the repository a ⭐.
