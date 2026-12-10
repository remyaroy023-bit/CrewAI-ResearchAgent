
from crewai import Agent, LLM
import os
from crewai_tools import SerperDevTool

# Web search tool for the Researcher
search_tool = SerperDevTool()

llm = LLM(
    model="openrouter/openrouter/free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7
)
def create_agents():
    researcher = Agent(
        role="Research Specialist",
        goal="Research the given topic.",
        backstory="You are an experienced researcher.",
        tools=[search_tool],
        llm=llm,
        verbose=True,
        max_iter=2,
        max_execution_time=120
    )

    writer = Agent(
        role="Professional Writer",
        goal="Write a structured research report.",
        backstory="You are an experienced research writer.",
        llm=llm,
        verbose=True
    )

    editor = Agent(
        role="Senior Editor",
        goal="Create a concise research summary of approximately 100 words.",
        backstory="You are an experienced editor.",
        llm=llm,
        verbose=True
    )

    return researcher, writer, editor
