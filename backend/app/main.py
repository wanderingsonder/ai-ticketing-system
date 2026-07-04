from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import TicketIn, TicketOut, ResolveIn, MetricsOut
from .router import route_ticket
from .storage import store

app = FastAPI(
    title="AI Ticketing & Support System",
    description=(
        "Auto-categorizes support tickets, recommends solutions, routes "
        "them to the right team, and tracks resolution metrics."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten to the deployed frontend URL in production
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tickets", response_model=TicketOut)
def create_ticket(ticket: TicketIn):
    routing = route_ticket(ticket.subject, ticket.description)
    record = store.create({
        "subject": ticket.subject,
        "description": ticket.description,
        "customer_name": ticket.customer_name,
        "customer_email": ticket.customer_email,
        **routing,
    })
    return record


@app.get("/tickets", response_model=list[TicketOut])
def list_tickets():
    return store.list()


@app.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    record = store.get(ticket_id)
    if not record:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return record


@app.post("/tickets/{ticket_id}/resolve", response_model=TicketOut)
def resolve_ticket(ticket_id: int, body: ResolveIn):
    record = store.resolve(ticket_id, body.resolution_note)
    if not record:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return record


@app.get("/metrics", response_model=MetricsOut)
def get_metrics():
    return store.metrics()
