import asyncio
from agents import Agent, Runner, WebSearchTool
from dotenv import load_dotenv

load_dotenv()


async def main():

    agent = Agent(
        name="ResearchAgent",
        model="gpt-4.1-mini",
        instructions="""
        You are a research assistant.

        If the user asks for current information,
        latest news, recent events, or web information,
        use the Web Search tool.
        """,
        tools=[
            WebSearchTool()
        ]
    )

    result = await Runner.run(
        agent,
        "What are the latest developments in Generative AI?"
    )

    print("\n===== FINAL OUTPUT =====\n")
    print(result.final_output)

    print("\n===== EXECUTION TRACE =====\n")

    for item in result.new_items:
        print(type(item).__name__)


if __name__ == "__main__":
    asyncio.run(main())