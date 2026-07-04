# PRD: AI Ticketing & Support System

**Candidate:** Mahendar R
**Scenario:** AI Ticketing & Support System (Intermediate)
**Suggested technologies used:** Python, NLP/ML (scikit-learn), FastAPI, React

## 1. Problem Statement
Support teams receive tickets across many categories (billing, bugs, feature requests, account issues, general questions) with no automatic way to classify, recommend a first response, or route them to the correct team. Manual triage is slow and inconsistent, and there is no visibility into resolution performance.

## 2. Goals
- Automatically classify incoming tickets into the correct category with a confidence score.
- Estimate ticket severity from language cues (urgency, frustration).
- Recommend diagnostic questions, candidate solutions, and a suggested first response per category.
- Route each ticket to the correct team with an SLA that tightens for high-severity tickets.
- Provide a live metrics dashboard for volume, resolution time, and category/severity/team breakdowns.

## 3. Non-Goals
- Real-time chat with customers (out of scope for this MVP).
- Multi-agent assignment within a team (routes to team level, not individual agent).
- Persistent database (MVP uses in-memory storage; swap path is documented in the README).

## 4. Users
- **Support agents** — view the queue, see the AI's classification/routing/suggested response, resolve tickets.
- **Team leads** — monitor the metrics dashboard to spot volume spikes or slow categories.

## 5. Requirements

### Functional
| ID | Requirement |
|---|---|
| F1 | System accepts a ticket (subject, description, optional customer info) via API. |
| F2 | System classifies the ticket into one of 5 categories with a confidence score. |
| F3 | System estimates severity (Low/Medium/High/Critical) from keyword cues. |
| F4 | System returns a recommended team, SLA, diagnostic questions, candidate solutions, and a suggested first response. |
| F5 | System lists all tickets and supports marking a ticket resolved. |
| F6 | System exposes aggregate metrics (volume, resolution time, breakdowns, avg. confidence). |
| F7 | Dashboard lets an agent submit a ticket, browse the queue, inspect routing details, and resolve tickets. |

### Non-Functional
| ID | Requirement |
|---|---|
| N1 | Classification + routing response returned in well under 1 second per ticket. |
| N2 | Backend and frontend are independently deployable services. |
| N3 | Storage layer is swappable without changing the API contract. |

## 6. Solution Overview
- **Ticket classifier**: TF-IDF vectorizer (unigrams + bigrams) + Logistic Regression, trained on a curated 75-example synthetic dataset spanning 5 categories. Fast to train (<1s at startup), easy to extend with real historical tickets later.
- **Severity estimator**: keyword heuristics for urgency and frustration signals, layered on top of the category prediction.
- **Solution recommender**: a per-category knowledge base with diagnostic questions, candidate solutions, responsible team, base SLA, and a suggested first response template.
- **Smart router**: combines classifier output + severity to pick a team and tighten the SLA when severity is High/Critical.
- **Metrics dashboard**: React + Recharts frontend polling the FastAPI backend every 5 seconds, showing volume, resolution time, category/severity breakdowns, and classifier confidence.

## 7. Evaluation Criteria Mapping
| Criterion | How this project addresses it |
|---|---|
| Classification accuracy | TF-IDF + Logistic Regression trained on category-representative examples; returns a confidence score per prediction. |
| Solution relevance | Knowledge base maps each category to specific diagnostic questions and candidate solutions, not generic text. |
| Routing efficiency | Deterministic team mapping + severity-based SLA tightening, computed in a single pipeline call. |
| Resolution time | Tracked per-ticket (created_at → resolved_at) and aggregated in `/metrics`. |
| Dashboard quality | Live queue, ticket detail view with full routing rationale, and category/severity charts. |

## 8. Future Improvements
- Replace synthetic training data with real historical tickets once available.
- Add per-agent assignment and workload balancing within a team.
- Add authentication and role-based views (agent vs. team lead).
- Persist tickets in Postgres and add historical trend charts.
