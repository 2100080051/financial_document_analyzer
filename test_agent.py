# test_agent.py
import os
from dotenv import load_dotenv
from agents import make_financial_analyst, get_llm
from task import make_analysis_task
from crewai import Crew, Process

load_dotenv()

def main():
    # Fake document text
    doc_text = """
    Tesla Q2 2025 Update:
    Revenue: $24.3B (+12% YoY)
    Gross Margin: 17.2% (down from 19.5% last quarter)
    Operating Margin: 10.8%
    EPS: $1.32
    Guidance: Targeting 2M vehicle deliveries in FY2025.
    Risks: Supply chain volatility, increased EV competition, regulatory uncertainty in EU/China.
    """


    analyst = make_financial_analyst("dummy.pdf")


    task = make_analysis_task(analyst, user_query="Focus on revenue, margins, guidance, and key risks")

    
    crew = Crew(
        tasks=[task],
        process=Process.sequential,
        verbose=True,
        inputs={"doc_text": doc_text},
        manager_llm=get_llm(),   # ✅ ensures Crew uses our wrapper
    )

    result = crew.kickoff()
    print("\n===== FINAL RESULT =====")
    print(result)

if __name__ == "__main__":
    main()
