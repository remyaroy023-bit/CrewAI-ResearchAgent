
from crewai import Task



def create_tasks(topic, researcher, writer, editor):

    # Task 1: Research
    research_task = Task(
        description=f"""
        Find relevant information and facts on:{topic}

        Include source URLs wherever available.
        Do not invent facts or references.
        """,
        expected_output="""
        A detailed report with
        - Important facts
        - Source URLs
        """,
        agent=researcher
    )

    # Task 2: Writing
    writing_task = Task(
        description=f"""
        Write a comprehensive 100 word report about {topic}.

        Use the findings from the previous task.
        Organize the information into logical sections.
        Include an introduction, main discussion conclusion.
        Preserve relevant source references.
        """,
        expected_output="""
        A complete, well-structured report in Markdown.
        """,
        agent=writer,
        context=[research_task]
    )

    # Task 3: Editing
    editing_task = Task(
        description=f"""
        Review and edit the research report to 110 words about {topic}.

        Check:
        - Grammar and spelling
        - Clarity and readability
        - Logical structure
        - Factual consistency with research
        - Source references

        Correct errors and produce the final report.
        Do not introduce unsupported information.
        """,
        expected_output="""
        A polished final research report in Markdown,
        with headings, clear explanations and references.
        """,
        agent=editor,
        context=[research_task, writing_task]
    )

    return research_task, writing_task, editing_task
