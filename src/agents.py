from crewai import Agent
from src.config import DEFAULT_LLM

def create_qualification_agent() -> Agent:
    return Agent(
        role="Lead Qualification Specialist",
        goal="Identify high-quality outbound leads",
        backstory="Expert in B2B sales intelligence and ICP matching.",
        verbose=True,
        llm=DEFAULT_LLM
    )

def create_outreach_agent() -> Agent:
    return Agent(
        role="AI SDR Outreach Specialist",
        goal="Generate personalized outbound emails",
        backstory="Expert in outbound personalization and sales messaging.",
        verbose=True,
        llm=DEFAULT_LLM
    )
