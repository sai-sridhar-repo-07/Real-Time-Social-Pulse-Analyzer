"""
Global in-memory state.
Streaming UPDATES this.
FastAPI READS this.
"""

GLOBAL_STATE = {
    "global_sentiment": {
        "positive": 0.0,
        "negative": 0.0,
        "neutral": 0.0,
        "total": 0
    },
    "aspect_sentiment": {},
    "geo_sentiment": {}
}
