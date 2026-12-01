# StayPilot AI

**A multi-agent, voice-enabled hotel concierge and reservation system.**

StayPilot AI combines real-time voice interaction, agentic workflows, retrieval-augmented generation (RAG), persistent memory, and human-in-the-loop approvals to help hotel guests discover facilities, manage reservations, and request services through a unified web application.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-TypeScript-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agent_Orchestration-1C3C3C)](https://github.com/langchain-ai/langgraph)
[![LiveKit](https://img.shields.io/badge/LiveKit-Real--Time_Voice-171717)](https://livekit.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Langfuse](https://img.shields.io/badge/Langfuse-Observability-6D28D9)](https://langfuse.com/)

[Features](#key-features) · [Screenshots](#application-screenshots) · [Architecture](#system-architecture) · [Quick Start](#getting-started) · [Observability](#observability-with-langfuse) · [Limitations](#current-limitations)

<!-- Add the actual screenshot at this path before publishing. -->
![StayPilot AI overview dashboard](docs/screenshots/ui/overview.png)
*Guest workspace for Azure Bay Resort.*

> **Portfolio MVP:** Azure Bay Resort is a fictional hotel in Negombo, Sri Lanka. All guest information, reservations, and hotel knowledge used in the demonstration are synthetic. No real payments or hotel bookings are processed.

## Project Overview

Traditional hotel service interfaces often require guests to navigate several menus or contact reception for routine requests. StayPilot AI provides a conversational interface backed by specialized AI agents and deterministic business services.

Instead of allowing an LLM to directly modify business records, the system separates reasoning, retrieval, authorization, and execution. Reservation and service-request mutations require explicit approval, while availability, pricing, and guest ownership checks remain in the backend.

## Key Features

| Capability | Description |
| --- | --- |
| Multi-agent orchestration | LangGraph supervisor routes requests to reservation, concierge, and guest services agents and combines their results. |
| Conversational text interface | Multi-turn chat, Markdown responses, persistent backend conversation threads, and interactive confirmation cards. |
| Real-time voice assistant | LiveKit WebRTC, Deepgram speech-to-text and text-to-speech, Silero VAD, turn detection, and interruption handling. |
| Retrieval-augmented generation | Semantic retrieval from a curated hotel knowledge base stored in Qdrant. |
| Human-in-the-loop execution | Proposed reservations, cancellations, and service requests are reviewed before execution. |
| Four-tier memory | Short-term conversation state, long-term preferences, episodic guest history, and curated procedural workflows. |
| MCP tool integration | Read-only hotel information, room availability, and knowledge retrieval exposed through a separate MCP server. |
| Guest dashboards | Reservation history, service request tracking, and stored preferences with TanStack Query caching. |
| Observability | Langfuse traces for instrumented LangGraph workflows and model calls, alongside application logs. |
| Transaction safety | Guest-scoped access, backend validation, database constraints, and idempotent operation identifiers. |

## Application Screenshots

<!-- Replace these image files with screenshots captured from the running application. -->

| AI Concierge | Human-in-the-Loop Approval |
| :---: | :---: |
| ![AI chat with grounded hotel information](docs/screenshots/ui/ai-chat.png) | ![Reservation proposal awaiting approval](docs/screenshots/ui/confirmation-card.png) |
| Multi-turn conversation and hotel knowledge retrieval | Explicit approval or rejection before a database-changing action |

| Real-Time Voice Assistant | Reservation Management |
| :---: | :---: |
| ![Voice assistant and live transcript](docs/screenshots/ui/voice-assistant.png) | ![Reservation history dashboard](docs/screenshots/ui/reservations.png) |
| Browser-based voice interaction, transcripts and audio controls | Guest-scoped reservations and status tracking |

| Guest Services | Long-Term Memory |
| :---: | :---: |
| ![Guest service requests dashboard](docs/screenshots/ui/guest-services.png) | ![Saved guest preferences dashboard](docs/screenshots/ui/preferences.png) |
| Track housekeeping, room service and other requests | Persistent preferences across conversation sessions |

<!-- Optional: add a demo video link after recording and uploading it.
## Demo Video
[Watch the StayPilot AI walkthrough](YOUR_DEMO_VIDEO_URL)
-->

## System Architecture

```mermaid
flowchart TD
    Guest[Hotel Guest] --> UI[React and TypeScript Guest Portal]
    UI -->|REST requests| Proxy[Local Vite API Proxy]
    Proxy -->|Server-side demo API key| API[FastAPI]
    API -->|Voice session credentials| UI
    UI <-->|WebRTC audio and transcripts| LK[LiveKit Cloud]
    LK <-->|Audio and session events| Voice[LiveKit Voice Worker]
    Voice <-->|STT and TTS| DG[Deepgram]
    Voice --> VAD[Silero VAD and Turn Detection]
    Voice -->|Chat and confirmation API| API

    API --> Graph[LangGraph Orchestration]
    API -->|Read-only dashboard queries| PG[(Supabase PostgreSQL)]
    Graph --> Memory[Memory Layer]
    Graph --> Supervisor[Supervisor Agent]
    Supervisor --> Reservation[Reservation Agent]
    Supervisor --> Concierge[Concierge Agent]
    Supervisor --> Services[Guest Services Agent]
    Reservation --> MCP[MCP Client and Hotel Tool Server]
    Concierge --> MCP
    MCP -->|Read business data| PG
    MCP -->|Retrieve hotel knowledge| QD[(Qdrant)]
    Services -->|Guest-scoped reads| PG
    Reservation --> HITL[Human Approval Gate]
    Services --> HITL
    HITL -->|Approved action| Executor[Deterministic Action Executor]
    Executor --> PG
    Memory <-->|Checkpoints, preferences and history| PG
    Graph <-->|Model inference| Groq[Groq LLM API]
    Graph -.->|Instrumented traces| LF[Langfuse]
```

The text and voice interfaces use the same backend orchestration and business rules. They maintain separate conversation threads while sharing the synthetic guest's durable preferences and historical records.

### Multi-Agent Orchestration

| Agent | Responsibility |
| --- | --- |
| Supervisor | Classify user intent, create a routing plan, coordinate specialized agents, and combine responses. |
| Reservation Agent | Retrieve room categories, check availability, prepare booking quotes and propose cancellations. |
| Concierge Agent | Answer grounded questions about facilities, restaurant menus, policies, transportation, and local attractions. |
| Guest Services Agent | Retrieve guest service history and prepare eligible service requests or cancellations. |

The supervisor can route a compound request to multiple specialized agents. The current workflow executes the selected agents through the graph; it does not claim parallel agent execution.

**Example:** “Tell me the price of an Ocean View room, the pool opening hours, and my previous service requests.”

```mermaid
flowchart LR
    A[Compound request] --> B[Supervisor]
    B --> C[Reservation Agent]
    C --> D[Concierge Agent]
    D --> E[Guest Services Agent]
    E --> F[Final response]
```

### Human-in-the-Loop Transactions

```mermaid
flowchart TD
    A[Guest request] --> B[Collect required details]
    B --> C[Validate and prepare proposal]
    C --> D[Persist pending action and interrupt graph]
    D --> E{Explicit guest decision}
    E -->|Reject| F[Discard proposal]
    E -->|Approve| G[Resume graph and validate ownership]
    G --> H[Recheck availability and business rules]
    H --> I{Validation passes?}
    I -->|Yes| J[Execute idempotent database operation]
    I -->|No| K[Return failure or request a new proposal]
    J --> L[Return actual execution result]
    F --> L
    K --> L
```

The confirmation request contains a thread ID, an action ID, and an approval boolean. The authoritative action arguments remain in the backend checkpoint. A completed graph response is not automatically treated as a successful booking; the actual execution result is returned to the guest.

### Four-Tier Memory

| Memory tier | Implementation | Example |
| --- | --- | --- |
| Short-term | LangGraph state and PostgreSQL checkpointer | Remember dates and room category during a booking conversation. |
| Long-term | Guest preference records in PostgreSQL | Remember that a guest prefers vegetarian meals or Ocean View rooms. |
| Episodic | Guest-scoped retrieval of historical reservation and service records | Refer to previous hotel stays or service requests. |
| Procedural | Curated, versioned workflow definitions | Follow the required booking and cancellation steps. |

Long-term memory is limited to supported preference fields. Episodic memory retrieves authoritative business history rather than inventing past interactions, and procedural memory is developer-defined rather than automatically learned.

### RAG and MCP Integration

The knowledge base contains synthetic hotel policies, facilities, restaurant menus, transportation information, local attractions, and FAQs.

```mermaid
flowchart LR
    A[Hotel Markdown documents] --> B[Chunk and embed]
    B --> C[(Qdrant)]
    D[Guest question] --> E[Concierge Agent]
    E --> F[MCP knowledge search]
    F --> C
    C -->|Relevant chunks| F
    F --> G[Grounded LLM response]
```

- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions).
- **Vector store:** Qdrant, collection `staypilot_hotel_knowledge`.
- **Retrieval:** semantic similarity search over document chunks, with relevance filtering and source metadata.
- **MCP transport:** Streamable HTTP; the hotel tool server exposes room categories, room availability, and knowledge search.
- **Write operations:** handled separately by the controlled backend action executor, not by unrestricted MCP database access.

### Voice Pipeline

```mermaid
flowchart LR
    A[Browser microphone] --> B[LiveKit WebRTC]
    B --> C[Voice Worker]
    C --> D[Deepgram STT]
    C --> E[Silero VAD and Turn Detection]
    D --> F[Completed guest turn]
    E --> F
    F --> G[FastAPI and LangGraph]
    G --> H[Deepgram TTS]
    H --> B
    B --> I[Browser audio output]
```

Each web voice session is designed to use a unique room and participant identity, a short-lived microphone-scoped access token, and named agent dispatch. The worker forwards completed guest turns to the same chat API used by the text interface. Voice confirmation uses explicit phrases and a proposal-playback gate; spoken approval remains an area requiring further verification.

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, React Router |
| API communication | Axios, TanStack Query |
| Backend | Python 3.12, FastAPI, Pydantic, SQLAlchemy, Alembic, uv |
| AI orchestration | LangGraph, LangChain |
| LLM inference | Groq API, configured model `openai/gpt-oss-120b` |
| RAG | Qdrant, Sentence Transformers |
| Tool integration | Model Context Protocol (MCP) |
| Database | Supabase PostgreSQL, LangGraph PostgreSQL checkpointer |
| Voice | LiveKit Agents, WebRTC, Deepgram Nova-3 STT, Deepgram Aura-2 TTS, Silero VAD |
| Observability | Langfuse, structured application logs |
| Local infrastructure | Docker for Qdrant; full application containerization is a deployment milestone |

## Project Structure

The main application is organized into separate backend and frontend modules:

```text
StayPilot-AI/
├── backend/
│   ├── src/
│   │   ├── api/                 # FastAPI routers and dependencies
│   │   ├── infrastructure/      # Configuration and observability
│   │   ├── memory/              # Four-tier memory components
│   │   ├── orchestration/       # LangGraph state, routing and confirmation
│   │   ├── mcp_clients/          # MCP client integration
│   │   ├── mcp_servers/          # Hotel tool server
│   │   ├── schemas/              # Pydantic contracts
│   │   ├── services/             # Deterministic business services
│   │   ├── tools/                # Agent tool definitions
│   │   ├── voice/                # LiveKit worker, STT, VAD and TTS
│   │   └── main.py
│   ├── scripts/                 # Database initialization and RAG ingestion
│   ├── tests/                   # Integration and component checks
│   ├── pyproject.toml
│   └── uv.lock
├── frontend/
│   ├── src/
│   │   ├── api/                 # Shared Axios client and errors
│   │   ├── components/          # Layout, shared and UI components
│   │   ├── config/              # Navigation and query configuration
│   │   ├── features/            # Chat, voice, reservations, services, preferences
│   │   ├── pages/               # Guest-facing application pages
│   │   └── routes/
│   ├── package.json
│   └── vite.config.ts
├── data/                        # Synthetic data and hotel knowledge documents
├── docs/
│   └── screenshots/
│       ├── ui/
│       ├── architecture/
│       └── observability/
├── .env.example
├── .gitignore
└── README.md
```

This is a high-level module map rather than an exhaustive listing of every file.

## Getting Started

### Prerequisites

- Python 3.12 and [uv](https://docs.astral.sh/uv/).
- Node.js compatible with the project's Vite version, and npm.
- Docker for the local Qdrant instance.
- A PostgreSQL database (the demo uses Supabase).
- Groq credentials for AI chat, and LiveKit and Deepgram credentials for voice.
- Optional Langfuse credentials for remote tracing.

### 1. Install dependencies

From the repository root:

```bash
cd backend
uv sync
cd ../frontend
npm ci
cd ..
```

### 2. Configure environment variables

```bash
cp .env.example .env
cp frontend/.env.example frontend/.env
```

Use the repository's `.env.example` as the definitive list of settings. The principal configuration groups are:

| Setting | Purpose |
| --- | --- |
| `DATABASE_URL` | PostgreSQL connection string |
| `DEMO_API_KEY`, `DEMO_GUEST_EMAIL` | Local synthetic guest authentication |
| `GROQ_API_KEY`, `LLM_MODEL` | LLM access and model selection |
| Qdrant and embedding settings | Hotel knowledge collection and retrieval |
| MCP endpoint settings | Hotel tool server connection |
| `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` | Voice room and worker configuration |
| `LIVEKIT_AGENT_NAME` | Named agent dispatch (`staypilot-voice-agent`) |
| `DEEPGRAM_API_KEY`, `DEEPGRAM_STT_MODEL`, `DEEPGRAM_TTS_MODEL` | Speech recognition and synthesis |
| `VOICE_BACKEND_URL` | Backend URL used by the voice worker (`http://127.0.0.1:8081`) |
| `LANGFUSE_ENABLED`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_BASE_URL` | Optional tracing configuration |

Frontend `.env`:

```dotenv
VITE_APP_NAME="StayPilot AI"
API_PROXY_TARGET=http://127.0.0.1:8081
```

Never place backend credentials in variables prefixed with `VITE_`. The local Vite proxy adds the demo API key on the server side.

### 3. Initialize data and the knowledge base

If the existing Qdrant container has already been configured:

```bash
docker start staypilot-qdrant
```

For a fresh local Qdrant installation, an equivalent development instance can be created with:

```bash
docker run -d --name staypilot-qdrant \
  -p 127.0.0.1:6333:6333 \
  -v staypilot-qdrant-data:/qdrant/storage \
  qdrant/qdrant
```

For reproducible deployments, pin the image to the version validated with your project. Use a disposable demo database and review the migrations and seed scripts before running them:

```bash
cd backend
uv run alembic upgrade head
uv run python -m scripts.seed_data
uv run python -m scripts.setup_checkpointer
uv run python -m scripts.ingest_knowledge_base
```

### 4. Run the application

Start each service in a separate terminal. Run Python commands from `backend/` and npm commands from `frontend/`.

| Terminal | Command |
| --- | --- |
| MCP tool server | `uv run python -m src.mcp_servers.hotel_server` |
| FastAPI backend | `uv run uvicorn src.main:app --reload --host 127.0.0.1 --port 8081` |
| LiveKit voice worker | `uv run python -m src.voice.worker dev` |
| React frontend | `npm run dev` |

Keep Qdrant running. The voice worker is needed only for voice functionality.

| Local interface | URL |
| --- | --- |
| Guest portal | [http://localhost:5173](http://localhost:5173) |
| FastAPI OpenAPI documentation | [http://127.0.0.1:8081/docs](http://127.0.0.1:8081/docs) |
| Qdrant dashboard | [http://127.0.0.1:6333/dashboard](http://127.0.0.1:6333/dashboard) |
| MCP transport endpoint | `http://127.0.0.1:8002/mcp` |

The current development proxy is intended for localhost only. A production build requires a separately configured, protected API gateway. Do not expose this shared-demo-guest implementation to the public internet.

## API Overview

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/v1/chat` | Send a chat message and continue a conversation. |
| POST | `/api/v1/chat/confirm` | Approve or reject a pending operation. |
| POST | `/api/v1/voice/session` | Issue voice room credentials and named agent dispatch configuration. |
| GET | `/api/v1/guests/me` | Retrieve the demo guest profile. |
| GET | `/api/v1/guests/me/preferences` | Retrieve persisted guest preferences. |
| GET | `/api/v1/reservations` | Retrieve guest reservation history. |
| GET | `/api/v1/service-requests` | Retrieve guest service request history. |

The running FastAPI OpenAPI schema is the source of truth for exact routes and response fields.

### Example chat request

With FastAPI running and `DEMO_API_KEY` set in your terminal environment:

```bash
curl --fail-with-body -X POST http://127.0.0.1:8081/api/v1/chat \
  -H "X-API-Key: ${DEMO_API_KEY:?Set your local demo API key}" \
  -H 'Content-Type: application/json' \
  -d '{"message":"What room categories do you offer?"}'
```

The response contains a thread ID, response text, execution status, optional confirmation details, and LLM call count. Send the returned thread ID with subsequent messages to continue the conversation.

### Confirming an operation

An operation proposal returns `status: awaiting_confirmation`. To approve or reject it, the client submits the actual thread and action IDs returned by the backend:

```json
{
  "thread_id": "<returned-thread-uuid>",
  "action_id": "<returned-action-uuid>",
  "approved": true
}
```

Submit this payload to `/api/v1/chat/confirm` only after reviewing the actual proposal. Use `false` to reject it. Avoid automatically retrying an uncertain transaction outcome.

## Observability with Langfuse

Langfuse is integrated into the graph execution layer to help inspect agentic workflows, model calls, latency, errors, and conversation-level correlation. It complements application logs rather than replacing them.

![Langfuse execution trace showing multi-agent orchestration](docs/screenshots/observability/langfuse-trace.png)
*An instrumented execution trace showing the graph and its child observations. Capture a real multi-agent or booking preparation trace.*

| Model and Tool Execution | Performance and Trace Analytics |
| :---: | :---: |
| ![Detailed Langfuse trace observation](docs/screenshots/observability/langfuse-observation.png) | ![Langfuse analytics dashboard](docs/screenshots/observability/langfuse-analytics.png) |
| Inspect recorded model calls, timing and tool observations | Explore recorded latency, usage and error patterns |

The trace detail available depends on the instrumentation and provider metadata. Not every external operation is independently traced, and token or cost information should only be reported when actually recorded. Screenshots must use synthetic requests and exclude API keys, tokens, identifiers or sensitive content.

<!-- Optional evidence from the local developer environment. -->
![MCP hotel tool execution logs](docs/screenshots/observability/mcp-execution.png)
*Read-only hotel tool calls through the MCP server.*

### Evaluation and Validation

The evaluation approach prioritizes realistic end-to-end scenarios for a portfolio MVP:

| Scenario | Expected behavior |
| --- | --- |
| Multi-intent query | Supervisor coordinates relevant specialized agents. |
| Hotel knowledge question | Retrieve supported information; acknowledge missing information. |
| Reservation rejection | No new reservation is created. |
| Reservation approval | Revalidate and execute only the approved proposal. |
| Duplicate confirmation | Prevent duplicate business operations. |
| Preference update | Persist the supported preference and retrieve it in a new conversation. |
| Voice session | Join the room, exchange audio and display transcripts. |
| Network failure | Surface uncertainty rather than fabricate success or blindly retry. |

Representative checks in the backend include LLM connectivity, voice backend integration, STT/TTS, VAD, and confirmation behavior. To check frontend compilation:

```bash
cd frontend
npm run build
npm run lint
```

**Validation status:** console voice integration and reservation proposal generation have been exercised during development. Spoken confirmation reliability was identified as an outstanding issue. Full browser-based integration, transaction acceptance tests and deployment should be verified against the current checkout before publishing results. No benchmark, test pass rate, or production performance claim is made here.

## Demo Walkthrough

Use only the synthetic demo guest and choose future, available dates:

1. Ask the AI concierge about room categories and swimming pool opening hours.
2. Request an Ocean View reservation, review the proposal, and reject the first attempt.
3. Prepare a fresh proposal, approve it in the text UI, and verify the actual reservation in the dashboard.
4. Update a preference through chat, start a new conversation, and inspect the Preferences page.
5. Start a voice session, ask a hotel question, and demonstrate audio, transcripts and mute controls.
6. Inspect the corresponding Langfuse trace and MCP execution logs.

## Current Limitations

- Local single-demo-guest authentication; no production multi-user login or tenant isolation.
- No real payments, external hotel PMS integration, or staff fulfillment interface.
- Text chat and voice use separate conversation threads; browser refresh recovery is not implemented.
- Spoken transaction approval requires additional verification; use text confirmation cards for reliable transaction demonstrations.
- Full application Docker Compose packaging, protected deployment, rate limiting, and automated reconciliation of uncertain operations remain deployment or hardening milestones.
- No production load-testing or latency guarantee.

**StayPilot AI**: An exploration of practical agentic AI engineering, real-time communication, persistent memory, and safe business workflow automation.
