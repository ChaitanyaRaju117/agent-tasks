import asyncio
from agents import Agent, Runner
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()


async def main():

    # Single Agent
    assistant = Agent(
        name="BasicAssistant",
        instructions="""
        You are a helpful AI assistant.
        Answer user questions clearly.
        """
    )

    # User Query
    result = await Runner.run(
        assistant,
        "Explain what Machine Learning is in 5 lines."
    )

    print("\n===== FINAL RESPONSE =====\n")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())