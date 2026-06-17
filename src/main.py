import logging
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.auth.router import router as auth_router
from src.claims.router import router as claims_router
from src.chat.router import router as chat_router
from src.tools_agent.router import router as agent_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

app = FastAPI(
    title="Health Insurance API",
    description="HIPAA-compliant health insurance API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(claims_router)
app.include_router(chat_router)
app.include_router(agent_router)


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
