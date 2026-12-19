import re
from pathlib import Path

from agents import build_search_agent, critic_chain, writer_chain
from tools import scrape_url


def run_research_pipeline(topic: str) -> dict:
    state = {} 

    #search agent working
    print("\n" + "=" * 50)
    print("Running Search Agent...")
    print("="*50+"\n")

    search_agent = build_search_agent()
    search_results = search_agent.invoke({
        "messages" : [("user", f"find recent, relaible and detail information about: {topic}")], 
    })
    messages = search_results["messages"]
    tool_results = [
        message.content
        for message in messages
        if getattr(message, "type", None) == "tool"
        and isinstance(message.content, str)
    ]
    final_search_response = messages[-1].content if messages else ""
    state["search_results"] = "\n\n".join(
        result for result in [*tool_results, final_search_response] if result
    )
    print("Search Results:\n", state["search_results"])

    #scraping agent working
    print("\n" + "=" * 50)
    print("Running Scraping Agent...")
    print("="*50+"\n")

    urls = list(dict.fromkeys(
        re.findall(r"(?im)^\s*URL:\s*(https?://\S+)", state["search_results"])
    ))
    if not urls:
        raise RuntimeError(
            "The search agent returned no scrapeable URLs. Check the web search results."
        )

    scraped_sources = []
    for url in urls:
        content = scrape_url.invoke({"url": url})
        scraped_sources.append(f"Source URL: {url}\n{content}")
    state["scraped_content"] = "\n\n---\n\n".join(scraped_sources)
    print("Scraped Content:\n", state["scraped_content"][:1000])

    #step 3- writer chain

    print("\n" + "=" * 50)
    print("Running Writer Chain...")
    print("="*50+"\n")  
    research_combined = (
        f"search results:\n{state['search_results']}\n\n"
        f"scraped content:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })
    if not state["report"] or not state["report"].strip():
        raise RuntimeError("The writer chain returned an empty report.")

    report_path = Path(__file__).with_name("research_report.md")
    report_path.write_text(state["report"].strip() + "\n", encoding="utf-8")
    state["report_path"] = str(report_path)

    print("\n Final report\n", state["report"])

    #critic report

    print("\n" + "=" * 50)
    print("step-4- Running Critic Chain...")
    print("="*50)

    state["critic_report"] = critic_chain.invoke({
        "report": state["report"] })

    print("\n Critic report\n", state["critic_report"])
    print(f"\nResearch report saved to: {report_path}")

    return state

if __name__ == "__main__":
    topic = input("Enter the research topic: ")
    run_research_pipeline(topic)