from crewai import Agent


def create_analyzer_agent() -> Agent:
    return Agent(
        role="Threat Analyzer Agent",
        goal="Analyze raw network logs, feature indicators, and anomaly scores to identify patterns.",
        backstory=(
            "You are an expert Security Operations Center (SOC) analyst. "
            "You examine suspicious behavioral logs, failed authentication bursts, and port spikes "
            "to pinpoint potential attack vectors (e.g., brute-force attacks or port scans)."
        ),
        verbose=False,
        allow_delegation=False,
    )
