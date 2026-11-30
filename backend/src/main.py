from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.infrastructure.config import settings

from src.api.routers import (
    rooms,
    guests,
    reservations,
    service_requests
)
from src.api.routers import chat
from src.api.routers import voice

from contextlib import asynccontextmanager

from langgraph.checkpoint.postgres import PostgresSaver

from src.memory.checkpointer import (
    create_checkpoint_pool
)

from src.services.graph_chat_service import (
    GraphChatService
)

from src.infrastructure.observability import (
    get_langfuse_client,
    shutdown_observability
)

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    force=True
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

@asynccontextmanager
async def lifespan(app: FastAPI):

    pool = create_checkpoint_pool()

    try:

        pool.open(wait=True)

        checkpointer = PostgresSaver(pool)

        app.state.graph_chat_service = (
            GraphChatService(
                checkpointer=checkpointer
            )
        )

        print("PostgreSQL checkpointer connected.")

        client = get_langfuse_client()

        if client is not None:

            print("Langfuse client initialized.")

        yield

    finally:

        try:

            shutdown_observability()

        finally:

            pool.close()

            print(
                "Checkpoint connection pool closed."
            )



app = FastAPI(
    title=settings.app_name,
    lifespan=lifespan,
    description="Multi-Agentic Voice AI Hotel Concierge",
    version="0.1.0"
)

app.include_router(
    chat.router,
    prefix="/api/v1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(
    rooms.router,
    prefix="/api/v1"
)

app.include_router(
    guests.router,
    prefix="/api/v1"
)

app.include_router(
    reservations.router,
    prefix="/api/v1"
)

app.include_router(
    service_requests.router,
    prefix="/api/v1"
)

app.include_router(
    voice.router,
    prefix="/api/v1"
)


@app.get("/")
def root():

    return {
        "application": settings.app_name,
        "version": "0.1.0",
        "environment": settings.app_env,
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


