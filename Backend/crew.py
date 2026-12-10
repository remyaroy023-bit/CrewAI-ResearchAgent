from crewai import Crew, Process
from Backend.agents import create_agents
from Backend.tasks import create_tasks

def run_research(topic):

    researcher, writer, editor = create_agents()

    research_task, writing_task, editing_task = create_tasks(
        topic,
        researcher,
        writer,
        editor
    )

    research_crew = Crew(
        agents=[researcher, writer, editor],
        tasks=[research_task, writing_task, editing_task],
        process=Process.sequential,
        verbose=True
    )

    result = research_crew.kickoff()

    return result.raw