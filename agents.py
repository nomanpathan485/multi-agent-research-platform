from langchain.agents import create_agent
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url    
from dotenv import load_dotenv
load_dotenv()

llm = ChatNVIDIA(
    model="nvidia/nemotron-3.5-lightning-30b-a3b",
    temperature=0,
)
# first agent is a search agent that can search the web and return the result
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )
# second agent is a scraping agent that can scrape the content of a url and return the result
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )

#writer chain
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

writer_chain = writer_prompt | llm.bind(thinking_mode=False) | StrOutputParser()

#critic chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest, objective and specific."),
    ("human", """Critically evaluate the research report below.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- Briefly highlight what the report does well.

Areas to Improve:
- Identify weak arguments, missing information, factual issues and unsupported claims.

Verdict:
- Give a one-line final assessment of the report.

Be strict, concise and constructive. Do not give undeserved praise or invent facts."""),
])

critic_chain = critic_prompt | llm.bind(thinking_mode=False) | StrOutputParser()