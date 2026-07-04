"""
Synthetic but representative training data for the ticket classifier.
Categories mirror the ones used in the support taxonomy:
Billing, Technical Bug, Feature Request, Account Issue, General
"""

TRAINING_DATA = [
    # --- Billing ---
    ("I was charged twice for my subscription this month", "Billing"),
    ("Why is my invoice higher than last month", "Billing"),
    ("I need a refund for the last payment", "Billing"),
    ("Can you explain this charge on my credit card", "Billing"),
    ("My payment failed but I was still billed", "Billing"),
    ("How do I update my billing address", "Billing"),
    ("I want to downgrade my plan to save money", "Billing"),
    ("The invoice PDF is missing tax details", "Billing"),
    ("Can I get a copy of last year's invoices", "Billing"),
    ("I was billed after I cancelled my subscription", "Billing"),
    ("What payment methods do you accept", "Billing"),
    ("My coupon code did not apply at checkout", "Billing"),
    ("I need to change my credit card on file", "Billing"),
    ("Why did the price increase without notice", "Billing"),
    ("Please cancel my subscription and stop billing me", "Billing"),

    # --- Technical Bug ---
    ("My app keeps crashing when I click save", "Technical Bug"),
    ("Getting error 500 on login", "Technical Bug"),
    ("The dashboard is not loading any data", "Technical Bug"),
    ("I get a blank screen after uploading a file", "Technical Bug"),
    ("The export button throws an error every time", "Technical Bug"),
    ("The API is returning a 503 error", "Technical Bug"),
    ("Search results are not updating correctly", "Technical Bug"),
    ("The mobile app freezes on the home screen", "Technical Bug"),
    ("Notifications are not being delivered", "Technical Bug"),
    ("The page is stuck on a loading spinner forever", "Technical Bug"),
    ("Login keeps failing with an unknown error", "Technical Bug"),
    ("Images are not rendering in the gallery view", "Technical Bug"),
    ("The system logs me out randomly every few minutes", "Technical Bug"),
    ("Data is not syncing between devices", "Technical Bug"),
    ("The checkout page throws a 404 error", "Technical Bug"),

    # --- Feature Request ---
    ("Can you add dark mode to the app", "Feature Request"),
    ("It would be great to have a bulk export option", "Feature Request"),
    ("Please add support for two factor authentication", "Feature Request"),
    ("Can we get a calendar integration feature", "Feature Request"),
    ("I would love keyboard shortcuts for faster navigation", "Feature Request"),
    ("Can you add multi language support", "Feature Request"),
    ("Please add the ability to schedule reports", "Feature Request"),
    ("It would help to have a mobile widget", "Feature Request"),
    ("Can you build an integration with Slack", "Feature Request"),
    ("I want to request a custom dashboard layout option", "Feature Request"),
    ("Please add offline mode support", "Feature Request"),
    ("Can we get role based permissions for teams", "Feature Request"),
    ("It would be useful to have an undo button", "Feature Request"),
    ("Can you add a dark theme for the reports section", "Feature Request"),
    ("Please consider adding API rate limit visibility", "Feature Request"),

    # --- Account Issue ---
    ("I cannot log into my account", "Account Issue"),
    ("How do I reset my password", "Account Issue"),
    ("My account got locked after too many attempts", "Account Issue"),
    ("I need to change the email linked to my account", "Account Issue"),
    ("I want to merge two accounts into one", "Account Issue"),
    ("My account was suspended and I do not know why", "Account Issue"),
    ("How do I delete my account permanently", "Account Issue"),
    ("I did not receive the verification email", "Account Issue"),
    ("Can you help me recover a deactivated account", "Account Issue"),
    ("I want to transfer ownership of my account", "Account Issue"),
    ("Two factor authentication is not letting me in", "Account Issue"),
    ("My username needs to be changed", "Account Issue"),
    ("I think someone else accessed my account", "Account Issue"),
    ("How do I add a team member to my account", "Account Issue"),
    ("My account shows the wrong subscription tier", "Account Issue"),

    # --- General ---
    ("How do I upgrade my plan", "General"),
    ("What are your support hours", "General"),
    ("Where can I find the user documentation", "General"),
    ("Do you have a mobile app available", "General"),
    ("How do I contact your sales team", "General"),
    ("Is there a free trial available", "General"),
    ("Can you tell me more about your data privacy policy", "General"),
    ("How do I configure SSO", "General"),
    ("What integrations do you currently support", "General"),
    ("How long does onboarding usually take", "General"),
    ("Where can I download the API documentation", "General"),
    ("Do you offer training sessions for new users", "General"),
    ("What is included in the enterprise plan", "General"),
    ("How do I provide feedback on a feature", "General"),
    ("Can you point me to your status page", "General"),
]

# Severity keyword hints used for routing/priority estimation
URGENT_KEYWORDS = [
    "urgent", "asap", "immediately", "right now", "production down",
    "outage", "cannot access", "critical", "emergency", "losing money",
    "security", "breach", "data loss", "cancel my account", "cancel my subscription",
]

FRUSTRATION_KEYWORDS = [
    "angry", "frustrated", "unacceptable", "worst", "terrible",
    "ridiculous", "furious", "disappointed", "again", "third time",
    "still not fixed", "no one has helped",
]
