import asyncio
from agents import Agent, Runner
from dotenv import load_dotenv

load_dotenv()


# Specialist Agent
research_agent = Agent(
    name="ResearchAgent",
    instructions="""
    You are an AI and Machine Learning expert.

    Explain technical topics clearly and in detail.
    """
)


# Main Agent
supervisor_agent = Agent(
    name="SupervisorAgent",
    instructions="""
    You are a supervisor agent.

    For technical topics related to AI, Machine Learning,
    Deep Learning, LLMs, Generative AI, or Technology,
    delegate the task to ResearchAgent.

    For simple non-technical questions,
    answer yourself.
    """,
    handoffs=[research_agent]
)


async def main():

    result = await Runner.run(
        supervisor_agent,
        "Explain how Large Language Models work."
    )

    print("\n===== FINAL OUTPUT =====\n")
    print(result.final_output)

    print("\n===== EXECUTION TRACE =====\n")

    for item in result.new_items:
        print(type(item).__name__)


if __name__ == "__main__":
    asyncio.run(main())