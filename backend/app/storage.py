from datetime import datetime
from typing import Optional


class TicketStore:
    """
    Simple in-memory store. Swap for Postgres/SQLite by keeping the
    same method signatures (create, get, list, resolve) and the rest
    of the app does not need to change.
    """

    def __init__(self):
        self._tickets: dict[int, dict] = {}
        self._next_id = 1

    def create(self, ticket: dict) -> dict:
        ticket_id = self._next_id
        self._next_id += 1
        record = {
            **ticket,
            "id": ticket_id,
            "status": "Open",
            "created_at": datetime.utcnow(),
            "resolved_at": None,
        }
        self._tickets[ticket_id] = record
        return record

    def get(self, ticket_id: int) -> Optional[dict]:
        return self._tickets.get(ticket_id)

    def list(self) -> list[dict]:
        return sorted(self._tickets.values(), key=lambda t: t["created_at"], reverse=True)

    def resolve(self, ticket_id: int, note: Optional[str]) -> Optional[dict]:
        record = self._tickets.get(ticket_id)
        if not record:
            return None
        record["status"] = "Resolved"
        record["resolved_at"] = datetime.utcnow()
        if note:
            record["resolution_note"] = note
        return record

    def metrics(self) -> dict:
        tickets = list(self._tickets.values())
        total = len(tickets)
        resolved = [t for t in tickets if t["status"] == "Resolved"]
        open_ = [t for t in tickets if t["status"] == "Open"]

        resolution_minutes = [
            (t["resolved_at"] - t["created_at"]).total_seconds() / 60
            for t in resolved
            if t["resolved_at"]
        ]
        avg_resolution = (
            round(sum(resolution_minutes) / len(resolution_minutes), 1)
            if resolution_minutes else None
        )

        def breakdown(key: str) -> dict[str, int]:
            counts: dict[str, int] = {}
            for t in tickets:
                counts[t[key]] = counts.get(t[key], 0) + 1
            return counts

        confidences = [t["confidence"] for t in tickets]
        avg_confidence = round(sum(confidences) / len(confidences), 3) if confidences else None

        return {
            "total_tickets": total,
            "open_tickets": len(open_),
            "resolved_tickets": len(resolved),
            "avg_resolution_minutes": avg_resolution,
            "category_breakdown": breakdown("category"),
            "severity_breakdown": breakdown("severity"),
            "team_breakdown": breakdown("assigned_team"),
            "avg_confidence": avg_confidence,
        }


store = TicketStore()
