import logging

from livekit.agents import (
    AgentServer,
    AgentSession,
    JobContext,
    JobProcess,
    cli
)

from src.infrastructure.config import settings

from src.voice.agent import StayPilotVoiceAgent
from src.voice.stt import get_stt
from src.voice.tts import get_tts
from src.voice.vad import get_vad

from src.voice.turn_detection import (
    get_turn_handling
)


logger = logging.getLogger(__name__)


server = AgentServer(

    ws_url=settings.livekit_url,

    api_key=settings.livekit_api_key,

    api_secret=(
        settings.livekit_api_secret
        .get_secret_value()

        if settings.livekit_api_secret

        else None
    ),

    # Built-in HTTP health endpoint
    host=settings.voice_worker_host,

    port=settings.voice_worker_port,

    # Prewarmed idle processes (not a concurrency limit)
    num_idle_processes=(
        settings.voice_worker_idle_processes
    )
)


def prewarm(proc: JobProcess):

    proc.userdata["vad"] = get_vad()

    logger.info("Silero VAD model prewarmed.")


server.setup_fnc = prewarm


@server.rtc_session(
    agent_name=settings.livekit_agent_name
)
async def entrypoint(ctx: JobContext):

    ctx.log_context_fields = {
        "room": ctx.room.name
    }

    # Create one voice session for this job.

    session = AgentSession(

        stt=get_stt(),

        tts=get_tts(),

        vad=ctx.proc.userdata["vad"],

        turn_handling=get_turn_handling()
    )

    @session.on("user_state_changed")
    def on_user_state_changed(event):

        logger.info(
            "User state: %s -> %s",
            event.old_state,
            event.new_state
        )

    @session.on("agent_state_changed")
    def on_agent_state_changed(event):

        logger.info(
            "Agent state: %s -> %s",
            event.old_state,
            event.new_state
        )

    await session.start(

        room=ctx.room,

        agent=StayPilotVoiceAgent()
    )

    await ctx.connect()


if __name__ == "__main__":

    cli.run_app(server)
