import os
from dotenv import load_dotenv

from openai import OpenAI
from crewai import Agent
import sys


sys.modules["crewai.llm.OpenAI"] = None


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")


class OpenAILLMWrapper:
    def __init__(self, client, model):
        self.client = client
        self.model = model

    def __call__(self, prompt, **kwargs):
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            **kwargs
        )
        return resp.choices[0].message.content

llm = OpenAILLMWrapper(client, MODEL)

def get_llm():
    print("DEBUG >>> Using our OpenAI Wrapper, not crewai.llm.OpenAI")
    return llm


def make_financial_analyst(_pdf_path: str) -> Agent:
    return Agent(
        role="Financial Analyst",
        goal="Extract revenue, margins, guidance, and risks from the financial document.",
        backstory="An experienced analyst who writes concise investor notes.",
        llm=llm,
        verbose=True,
        memory=False,
        allow_delegation=False,
        max_iter=2,
        max_rpm=30,
    )
