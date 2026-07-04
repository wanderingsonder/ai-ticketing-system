from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from .training_data import TRAINING_DATA, URGENT_KEYWORDS, FRUSTRATION_KEYWORDS


class TicketClassifier:
    """
    Lightweight, fast-to-train NLP classifier for support tickets.
    Uses TF-IDF features + Logistic Regression, trained at startup
    on a curated synthetic dataset. Swappable later for a larger
    real-world dataset or an embeddings-based model without changing
    the API surface.
    """

    def __init__(self):
        texts = [t for t, _ in TRAINING_DATA]
        labels = [l for _, l in TRAINING_DATA]

        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, stop_words="english")),
            ("clf", LogisticRegression(max_iter=1000)),
        ])
        self.pipeline.fit(texts, labels)
        self.classes_ = self.pipeline.named_steps["clf"].classes_

    def classify(self, text: str) -> dict:
        proba = self.pipeline.predict_proba([text])[0]
        ranked = sorted(zip(self.classes_, proba), key=lambda x: x[1], reverse=True)
        category, confidence = ranked[0]
        return {
            "category": category,
            "confidence": round(float(confidence), 3),
            "all_scores": {cls: round(float(p), 3) for cls, p in ranked},
        }

    @staticmethod
    def estimate_severity(text: str) -> str:
        lowered = text.lower()
        urgent_hit = any(k in lowered for k in URGENT_KEYWORDS)
        frustrated_hit = any(k in lowered for k in FRUSTRATION_KEYWORDS)

        if urgent_hit and frustrated_hit:
            return "Critical"
        if urgent_hit:
            return "High"
        if frustrated_hit:
            return "Medium"
        return "Low"


# Singleton instance trained once at import time
classifier = TicketClassifier()
