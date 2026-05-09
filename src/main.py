import pandas as pd
from crewai import Crew

from src.config import RECIPIENT_EMAIL
from src.tools.search import search_google
from src.tools.email import send_email
from src.agents import create_qualification_agent, create_outreach_agent
from src.tasks import create_qualification_task, create_outreach_task

def main():
    print("Fetching leads from Google Search...")
    search_results = search_google("SaaS founders LinkedIn startup")
    organic = search_results.get("organic", [])

    lead_list = []
    for result in organic[:10]:
        lead_list.append({
            "title": result.get("title"),
            "link": result.get("link"),
            "snippet": result.get("snippet")
        })

    leads_df = pd.DataFrame(lead_list)
    print(f"Found {len(leads_df)} leads.")
    print(leads_df.head())

    print("\\nInitializing Agents and Tasks...")
    qualification_agent = create_qualification_agent()
    outreach_agent = create_outreach_agent()

    qualification_task = create_qualification_task(qualification_agent, leads_df)
    outreach_task = create_outreach_task(outreach_agent)

    crew = Crew(
        agents=[qualification_agent, outreach_agent],
        tasks=[qualification_task, outreach_task],
        verbose=True
    )

    print("\\nStarting CrewAI Execution...")
    results = crew.kickoff()
    print("\\nCrewAI Execution Results:")
    print(results)

    print(f"\\nSending summary email to {RECIPIENT_EMAIL}...")
    html_content = """
    <h2>Hello!</h2>

    <p>
    This email was generated and sent
    by an autonomous AI SDR workflow.
    </p>

    <p>
    The AI system:
    - discovered leads
    - analyzed ICP fit
    - generated outreach
    - automated email delivery
    </p>
    """
    
    try:
        email_result = send_email(
            to_email=RECIPIENT_EMAIL,
            subject="AI SDR Demo",
            html_content=html_content
        )
        print("\\nEmail Result:")
        print(email_result)
    except Exception as e:
        print(f"\\nFailed to send email: {e}")

if __name__ == "__main__":
    main()
