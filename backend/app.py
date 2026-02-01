from fastapi import FastAPI
from backend.routes import router

app = FastAPI(
    title="Real-Time Social Pulse Analyzer",
    description="Live global, aspect-based, and geo sentiment intelligence",
    version="1.0.0"
)

# Register routes
app.include_router(router)
