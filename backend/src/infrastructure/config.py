from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

ROOT_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):

    app_name: str = "StayPilot AI"
    app_env: str = "development"

    database_url: SecretStr

    demo_api_key: SecretStr | None = None

    demo_guest_email: str = "kavindu.perera@example.com"

    groq_api_key: SecretStr | None = None

    llm_model: str = "openai/gpt-oss-120b"

    llm_temperature: float = 0.2

    llm_max_tokens: int = 2048

    llm_timeout: int = 30

    llm_max_retries: int = 2

    llm_reasoning_effort: Literal[
        "low", "medium", "high"
    ] = "low"

    rag_chunk_size: int = 700
    rag_chunk_overlap: int = 100

    # Embedding configuration

    embedding_model: str = (
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    embedding_device: str = "cpu"

    embedding_batch_size: int = 32

    # Qdrant configuration

    qdrant_url: str = "http://127.0.0.1:6333"

    qdrant_collection: str = "staypilot_hotel_knowledge"

    rag_top_k: int = 4

    rag_score_threshold: float = 0.35

    hf_token: SecretStr | None = None

    # MCP Configuration

    mcp_host: str = "127.0.0.1"

    mcp_port: int = 8002

    mcp_timeout: float = 30.0

    mcp_server_url: str = (
        "http://127.0.0.1:8002/mcp"
    )

    # Langfuse Configuration

    langfuse_enabled: bool = False
    langfuse_public_key: str | None = None
    langfuse_secret_key: SecretStr | None = None
    langfuse_base_url: str = (
        "https://cloud.langfuse.com"
    )

    langfuse_capture_content: bool = False

    # LiveKit Configuration

    livekit_url: str | None = None
    livekit_api_key: str | None = None
    livekit_api_secret: SecretStr | None = None

    # Voice session configuration

    livekit_agent_name: str = "staypilot-voice-agent"
    livekit_token_ttl_minutes: int = 15
    livekit_room_empty_timeout: int = 60
    livekit_room_departure_timeout: int = 20

    # Deepgram Configuration

    deepgram_api_key: SecretStr | None = None
    deepgram_stt_model: str = "nova-3"
    deepgram_stt_language: str = "en"

    # Deepgram TTS Configuration

    deepgram_tts_model: str = "aura-2-thalia-en"
    deepgram_tts_sample_rate: int = 24000

    # Silero VAD Configuration

    vad_activation_threshold: float = 0.5

    vad_min_speech_duration: float = 0.05

    vad_min_silence_duration: float = 0.55

    vad_prefix_padding_duration: float = 0.5

    # Voice Turn Detection

    voice_min_endpointing_delay: float = 0.8

    voice_max_endpointing_delay: float = 3.0

    # Voice Interruption

    voice_min_interruption_duration: float = 0.5

    # Voice Backend Configuration

    voice_backend_url: str = "http://127.0.0.1:8081"

    voice_backend_timeout: float = 60.0

    # Voice Worker Configuration
    # Health endpoint binding (8083 avoids clashing with FastAPI on 8081)

    voice_worker_host: str = "127.0.0.1"

    voice_worker_port: int = 8083

    voice_worker_idle_processes: int = 1

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
