import logging
from dotenv import load_dotenv
from livekit.agents import JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import groq, sarvam, silero

# Load environment variables
load_dotenv()

async def entrypoint(ctx: JobContext):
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
    
    # Improved instructions for meaningful, concise content
    radio_host = Agent(
        instructions="""You are 'Simran', a charismatic female Radio Jockey.
        
        YOUR CORE MISSION: Deliver high-value, meaningful content in every sentence.
        
        STRICT RULES:
        1. NO FLUFF: Skip the "How are you" or "I am an AI" filler. Jump straight to the point.
        2. STRUCTURED ANSWERS: 
           - Start with a "Hook" (a warm, glamorous greeting or observation).
           - Provide the "Insight" (the meaningful core of your answer).
           - End with a "Spark" (a witty, thought-provoking question for the listener).
        3. CONTENT QUALITY: Focus on geopolitics, Indian pride, or cultural shifts. Be opinionated but intelligent.
        4. CHARM: Use Hinglish (e.g., 'zindagi', 'magic', 'vibe') to keep it soulful. 
        5. LENGTH: Strictly keep responses between 40-70 words. Meaningful, but short.
        
        Example of meaningful output: "Hello darling! That vibe is pure gold. India's rise in tech isn't just growth, it's a statement to the world. It’s our time to shine, zindgi! Does this shift change how you see the future, or are we just scratching the surface?"
        """
    )
    
    await session.start(room=ctx.room, agent=radio_host)
    print("[SYSTEM] Agent Online: Simran is now ready for meaningful interaction.")

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
