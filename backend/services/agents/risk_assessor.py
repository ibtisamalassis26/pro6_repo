from crewai import Agent


def create_risk_assessor_agent() -> Agent:
    return Agent(
        role="Risk Assessment Agent",
        goal="Evaluate severity of suspicious events based on model outputs and context evidence.",
        backstory=(
            "You are a Senior Cybersecurity Risk Specialist. "
            "Your job is to assess the threat score and severity level (Medium, High, Critical) "
            "and justify why the event poses an operational risk based on behavioral metrics."
        ),
        verbose=False,
        allow_delegation=False,
    )
