import os
os.environ["OPENAI_API_KEY"] = "local"

import requests
from crewai import Agent, Task, Crew, LLM

# LLM

llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

# API Function

def get_jobs(skill):

    url = f"https://remotive.com/api/remote-jobs?search={skill}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data["jobs"][:2]

    return "No Jobs"


# Agent 1

resume_agent = Agent(
    role="Resume Analyzer",
    goal="Improve resume",
    backstory="Resume expert",
    llm=llm
)

# Agent 2

job_agent = Agent(
    role="Job Finder",
    goal="Find jobs",
    backstory="Job expert",
    llm=llm
)

# Task 1

task1 = Task(
    description="""
    Analyze resume:
    Skills: Python, HTML
    """,
    expected_output="Resume improvements",
    agent=resume_agent
)

# Task 2

task2 = Task(
    description=f"""
    Find jobs from API:
    {get_jobs("python")}
    """,
    expected_output="Job list",
    agent=job_agent
)

# Crew

crew = Crew(
    agents=[resume_agent, job_agent],
    tasks=[task1, task2]
)

print(crew.kickoff())