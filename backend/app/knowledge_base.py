"""
Solution knowledge base used by the recommender.
Each category maps to a set of candidate solutions with a short
diagnostic question set and a suggested first response, matching
the response-drafting patterns taught in the support playbook
(empathize, take ownership, give a timeline, offer next steps).
"""

KNOWLEDGE_BASE = {
    "Billing": {
        "team": "Billing Team",
        "sla_hours": 4,
        "diagnostic_questions": [
            "What is the last 4 digits of the card or the invoice number?",
            "When did the unexpected charge appear?",
            "Which plan are you currently on?",
        ],
        "solutions": [
            "Verify the charge against the billing history and issue a refund if it was a duplicate.",
            "Walk the customer through updating their payment method.",
            "Explain the proration logic if a plan change caused the discrepancy.",
        ],
        "suggested_response": (
            "Thanks for flagging this — I can see why an unexpected charge would be "
            "concerning. Let me pull up your billing history now and confirm exactly "
            "what happened. I'll have an update for you within {sla_hours} hours."
        ),
    },
    "Technical Bug": {
        "team": "Engineering Team",
        "sla_hours": 2,
        "diagnostic_questions": [
            "What device and browser (or app version) are you using?",
            "Does this happen every time, or only sometimes?",
            "Can you share a screenshot or the exact error message?",
        ],
        "solutions": [
            "Check recent deployment logs for related errors around the reported time.",
            "Ask the customer to clear cache / reinstall and confirm if the issue persists.",
            "Escalate to engineering with reproduction steps if it affects multiple users.",
        ],
        "suggested_response": (
            "I'm sorry this is getting in your way. I'm going to reproduce this on my "
            "end right now and check our system logs. I'll follow up within {sla_hours} "
            "hours with either a fix or a clear next step."
        ),
    },
    "Feature Request": {
        "team": "Product Team",
        "sla_hours": 48,
        "diagnostic_questions": [
            "What workflow would this feature help with?",
            "How often would you use it?",
            "Is there a workaround you're using today?",
        ],
        "solutions": [
            "Log the request in the product backlog with the customer's use case.",
            "Check if a similar feature already exists or is on the near-term roadmap.",
            "Offer a temporary workaround if one exists.",
        ],
        "suggested_response": (
            "Thanks for the suggestion — this is genuinely useful feedback. I've logged "
            "it with our product team along with your use case. I don't have a timeline "
            "yet, but I'll make sure it's on their radar."
        ),
    },
    "Account Issue": {
        "team": "Account Support",
        "sla_hours": 1,
        "diagnostic_questions": [
            "Can you confirm the email address on the account?",
            "Did you receive any error message when trying to log in?",
            "Have you tried resetting your password recently?",
        ],
        "solutions": [
            "Send a password reset link and confirm receipt.",
            "Manually unlock the account after identity verification.",
            "Escalate to security team if unauthorized access is suspected.",
        ],
        "suggested_response": (
            "I understand how disruptive it is to be locked out. Let's get you back in "
            "quickly — I'm going to verify your identity and take action right away."
        ),
    },
    "General": {
        "team": "Tier 1 Support",
        "sla_hours": 8,
        "diagnostic_questions": [
            "What specifically are you trying to accomplish?",
            "Have you checked the help center article on this topic?",
        ],
        "solutions": [
            "Point the customer to the relevant documentation.",
            "Answer directly if it's a quick factual question.",
            "Route to sales if it's a pricing or contract question.",
        ],
        "suggested_response": (
            "Great question — here's what I can tell you, and I'll point you to more "
            "detail if you'd like to dig deeper."
        ),
    },
}


def recommend_solution(category: str) -> dict:
    entry = KNOWLEDGE_BASE.get(category, KNOWLEDGE_BASE["General"])
    response = entry["suggested_response"].format(sla_hours=entry["sla_hours"])
    return {
        "team": entry["team"],
        "sla_hours": entry["sla_hours"],
        "diagnostic_questions": entry["diagnostic_questions"],
        "solutions": entry["solutions"],
        "suggested_response": response,
    }
