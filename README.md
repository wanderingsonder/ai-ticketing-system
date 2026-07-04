# AI Ticketing & Support System

An intelligent support ticketing system that auto-categorizes incoming tickets, recommends solutions, routes them to the right team, and tracks resolution metrics on a live dashboard.

Built for the Drytis Academy bootcamp scenario: **"Build an intelligent ticketing system that auto-categorizes issues, suggests solutions, routes tickets to the right teams, and tracks resolution metrics."**

## Architecture

```
ticketing-system/
├── backend/            FastAPI service
│   └── app/
│       ├── main.py            API routes
│       ├── classifier.py      TF-IDF + Logistic Regression ticket classifier
│       ├── training_data.py   Synthetic training set + severity keyword lists
│       ├── knowledge_base.py  Solution recommender (per category)
│       ├── router.py          Combines classifier + severity + KB into one routing decision
│       ├── storage.py         In-memory ticket store + metrics aggregation
│       └── models.py          Pydantic request/response schemas
└── frontend/           React + Vite dashboard (charts via Recharts)
```

### How a ticket flows through the system
1. **Classify** — subject + description are run through a TF-IDF vectorizer + Logistic Regression model trained on a curated dataset (Billing, Technical Bug, Feature Request, Account Issue, General).
2. **Estimate severity** — keyword heuristics detect urgency ("production down", "urgent") and frustration ("still not fixed", "third time") to assign Low / Medium / High / Critical.
3. **Recommend a solution** — the category maps to a knowledge-base entry with diagnostic questions, candidate solutions, the responsible team, and a suggested first response (styled after empathize → own → act → timeline).
4. **Route** — the ticket is assigned to a team (Engineering, Billing, Product, Account Support, Tier 1) with an SLA that tightens automatically if severity is High/Critical.
5. **Track** — every ticket is stored with timestamps; the `/metrics` endpoint aggregates totals, resolution time, category/severity/team breakdowns, and average classifier confidence for the dashboard.

## Running locally

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
API docs available at `http://localhost:8000/docs`.

### Frontend
```bash
cd frontend
npm install
cp .env.example .env      # set VITE_API_URL if backend isn't on localhost:8000
npm run dev
```
Dashboard available at `http://localhost:5173`.

## Deploying

- **Backend** → Render, Railway, or Fly.io (any host that runs `uvicorn app.main:app --host 0.0.0.0 --port $PORT`).
- **Frontend** → Vercel or Netlify. Set the `VITE_API_URL` environment variable to your deployed backend URL before building.

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tickets` | Submit a new ticket; returns full classification + routing decision |
| GET | `/tickets` | List all tickets, newest first |
| GET | `/tickets/{id}` | Get a single ticket |
| POST | `/tickets/{id}/resolve` | Mark a ticket resolved |
| GET | `/metrics` | Aggregate metrics for the dashboard |
| GET | `/health` | Health check |

## Extending this project

- Swap the in-memory `TicketStore` for Postgres/SQLite — the method signatures (`create`, `get`, `list`, `resolve`, `metrics`) are already the seam to do it without touching `main.py`.
- Swap `TfidfVectorizer` + `LogisticRegression` for an embeddings-based classifier once real historical ticket data is available.
- Add authentication and per-agent ticket assignment (not just per-team) for a multi-agent support desk.
