from typing import Any

from crewai import Crew, Process, Task

from services.agents.analyzer import create_analyzer_agent
from services.agents.reporter import create_reporter_agent
from services.agents.risk_assessor import create_risk_assessor_agent


def run_threat_analysis_crew(detection_data: dict[str, Any]) -> str:
    """Runs a multi-agent workflow to analyze and explain suspicious log events."""
    analyzer = create_analyzer_agent()
    risk_assessor = create_risk_assessor_agent()
    reporter = create_reporter_agent()

    event_context = (
        f"Source IP: {detection_data.get('source_ip')}\n"
        f"Destination IP: {detection_data.get('destination_ip')}\n"
        f"Anomaly Score: {detection_data.get('anomaly_score')}\n"
        f"Risk Level: {detection_data.get('risk_level')}\n"
        f"Baseline Rule Reason: {detection_data.get('rule_reason')}\n"
    )

    task1 = Task(
        description=f"Analyze the following event for potential attack patterns:\n{event_context}",
        expected_output="A concise evaluation of the likely attack behavior.",
        agent=analyzer,
    )

    task2 = Task(
        description="Assess the threat risk based on the analysis and highlight key evidence.",
        expected_output="An evaluation of risk level supported by log metrics.",
        agent=risk_assessor,
    )

    task3 = Task(
        description="Generate a brief incident summary formatted with Threat, Evidence, Risk, and Action.",
        expected_output="A clean, readable 3-4 sentence incident report.",
        agent=reporter,
    )

    crew = Crew(
        agents=[analyzer, risk_assessor, reporter],
        tasks=[task1, task2, task3],
        process=Process.sequential,
        verbose=False,
    )

    result = crew.kickoff()
    return str(result)
