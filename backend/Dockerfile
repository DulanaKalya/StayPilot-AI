# syntax=docker/dockerfile:1

ARG UV_VERSION=latest

FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv_bin


# ==========================================
# Common Python base image
# ==========================================

FROM python:3.12-slim AS base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        libgomp1 \
        libportaudio2 \
        libsndfile1 \
        tzdata \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app/backend


# ==========================================
# Stage 1: Build dependencies
# ==========================================

FROM base AS builder

COPY --from=uv_bin /uv /uvx /usr/local/bin/

ENV UV_PYTHON_DOWNLOADS=0 \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1

COPY backend/pyproject.toml backend/uv.lock ./

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync \
        --locked \
        --no-dev \
        --no-install-project

COPY backend/ ./

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync \
        --locked \
        --no-dev \
        --no-editable


# ==========================================
# Stage 2: Runtime
# ==========================================

FROM base AS runtime

RUN groupadd --gid 10001 appuser && \
    useradd \
        --uid 10001 \
        --gid 10001 \
        --create-home \
        appuser

ENV VIRTUAL_ENV=/app/backend/.venv \
    PATH="/app/backend/.venv/bin:$PATH" \
    HF_HOME=/home/appuser/.cache/huggingface \
    XDG_CACHE_HOME=/home/appuser/.cache

COPY --from=builder \
    --chown=appuser:appuser \
    /app/backend /app/backend

COPY --chown=appuser:appuser \
    data/ /app/data/

RUN mkdir -p /home/appuser/.cache && \
    chown -R appuser:appuser /home/appuser/.cache

USER appuser

EXPOSE 8081

CMD ["uvicorn", "src.main:app", \
     "--host", "0.0.0.0", \
     "--port", "8081"]