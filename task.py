from crewai import Task
from crewai import Agent

def make_analysis_task(agent: Agent, user_query: str = "") -> Task:
    return Task(
        description=(
            "Analyze the following financial document text and respond to the user query.\n\n"
            "DOCUMENT TEXT START:\n{doc_text}\nDOCUMENT TEXT END\n\n"
            "Steps:\n"
            "1. Identify company and period (if mentioned).\n"
            "2. Extract revenue, profit/EBIT, margins.\n"
            "3. Summarize key highlights.\n"
            "4. List material risks.\n"
            "5. Provide a concise investment recommendation.\n\n"
            f"User query: {user_query}"
        ),
        expected_output=(
            "JSON-like dict with keys: company, period, metrics, highlights, risks, recommendation."
        ),
        agent=agent,
        async_execution=False,
    )
