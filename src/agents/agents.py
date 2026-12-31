from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.tools.tools import build_web_search_tool, scrape_url

def get_llm(gemini_api_key: str):
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        max_output_tokens=2000,
        google_api_key=gemini_api_key,
    )

# First Agent
def build_search_agent(gemini_api_key: str, tavily_api_key: str):
    return create_agent(
        model=get_llm(gemini_api_key),
        tools=[build_web_search_tool(tavily_api_key)],
    )

# Second Agent
def build_reader_agent(gemini_api_key: str):
    return create_agent(
        model=get_llm(gemini_api_key),
        tools=[scrape_url],
    )

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

def build_writer_chain(gemini_api_key: str):
    return writer_prompt | get_llm(gemini_api_key) | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

def build_critic_chain(gemini_api_key: str):
    return critic_prompt | get_llm(gemini_api_key) | StrOutputParser()