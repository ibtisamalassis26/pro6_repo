from crewai import Agent


def create_reporter_agent() -> Agent:
    return Agent(
        role="Security Reporter Agent",
        goal="Synthesize technical threat analysis into concise, actionable security incident reports.",
        backstory=(
            "You are a Security Communications Officer. You turn technical analysis "
            "and risk ratings into brief, structured incident summaries for security operators, "
            "including recommended follow-up actions."
        ),
        verbose=False,
        allow_delegation=False,
    )
