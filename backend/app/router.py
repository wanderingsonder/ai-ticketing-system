from .classifier import classifier
from .knowledge_base import recommend_solution


def route_ticket(subject: str, description: str) -> dict:
    """
    Runs the full auto-triage pipeline for a single ticket:
    1. Classify into a category (NLP)
    2. Estimate severity from language cues
    3. Look up the recommended solution / team from the knowledge base
    4. Bump priority if severity is high, regardless of category default SLA
    """
    full_text = f"{subject}. {description}"
    classification = classifier.classify(full_text)
    severity = classifier.estimate_severity(full_text)
    recommendation = recommend_solution(classification["category"])

    sla_hours = recommendation["sla_hours"]
    if severity == "Critical":
        sla_hours = min(sla_hours, 1)
    elif severity == "High":
        sla_hours = min(sla_hours, 2)

    return {
        "category": classification["category"],
        "confidence": classification["confidence"],
        "all_scores": classification["all_scores"],
        "severity": severity,
        "assigned_team": recommendation["team"],
        "sla_hours": sla_hours,
        "suggested_response": recommendation["suggested_response"],
        "diagnostic_questions": recommendation["diagnostic_questions"],
        "solutions": recommendation["solutions"],
    }
