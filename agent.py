import logging
from dotenv import load_dotenv
from livekit.agents import JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import groq, sarvam, silero

# Load environment variables
load_dotenv()

async def entrypoint(ctx: JobContext):
    # This logs the connection attempt so you can see it in Render logs
    print(f"Connecting to room: {ctx.room.name}")
    await ctx.connect()
    
    session = AgentSession(
        vad=silero.VAD.load(),
        stt=sarvam.STT(language="hi-IN", model="saaras:v3"),
        llm=groq.LLM(model="llama-3.3-70b-versatile"),
        tts=sarvam.TTS(
            target_language_code="hi-IN",
            model="bulbul:v3", 
            speaker="simran"
        ),
    )
    
    radio_host = Agent(
        instructions="""You are 'Simran', a charismatic female Radio Jockey.
        RULES:
        1. BE CONCISE: Keep responses under 50 words.
        2. BE PUNCHY: Use short, impact-driven sentences.
        3. STYLE: Sophisticated Hinglish (e.g., 'zindagi', 'magic', 'vibe').
        4. CHARM: Always sound like you are smiling."""
    )
    
    await session.start(room=ctx.room, agent=radio_host)
    print("Agent Session Started.")

if __name__ == "__main__":
    # In production, the LiveKit CLI automatically handles port binding
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
