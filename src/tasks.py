from crewai import Task, Agent
import pandas as pd

def create_qualification_task(agent: Agent, leads_df: pd.DataFrame) -> Task:
    description = f"""
    Analyze these outbound leads:

    {leads_df.to_string()}

    Identify:
    - best prospects
    - ICP fit
    - personalization opportunities
    - outreach angles
    """
    
    return Task(
        description=description,
        expected_output="Qualified outbound leads",
        agent=agent
    )

def create_outreach_task(agent: Agent) -> Task:
    description = """
    Create:
    - personalized cold email
    - LinkedIn outreach
    - follow-up message

    for SaaS founders struggling with:
    - manual lead generation
    - poor personalization
    - slow outreach
    """
    
    return Task(
        description=description,
        expected_output="AI outbound campaign",
        agent=agent
    )
