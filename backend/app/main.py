import app.config
from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="YouTube RAG Backend",
    version="1.0.0"
)

# Register all API routes
app.include_router(router)
