# Multi-Agent Research System

## Purpose

This project is a command-line research assistant. Given a topic, it searches the
web, retrieves source-page content, writes a structured research report, and
asks a second model call to critique that report. The intent is to keep the
research stages separate so the final report can use both search snippets and
extracted page content.

## Project structure

| File | Responsibility |
| --- | --- |
| `pipeline.py` | Runs the end-to-end research workflow and saves the report. |
| `agents.py` | Configures the NVIDIA chat model, search/reader agents, and writer/critic chains. |
| `tools.py` | Defines the Tavily web-search tool and URL content-extraction tool. |
| `requirements.txt` | Lists Python dependencies for this project and its wider planned system. |
| `research_report.md` | Generated output. Replaced when the pipeline runs successfully. |

### Main workflow

1. `pipeline.py` asks for a topic and invokes the LangChain search agent.
2. The search tool returns up to five results with titles, URLs, and snippets.
   The pipeline keeps the search tool messages as well as the agent's final
   response so the original URLs are not lost in a summary.
3. The pipeline extracts URLs from the search results and calls `scrape_url`
   directly for each one. The scraper uses Trafilatura first, then falls back
   to BeautifulSoup for common content blocks.
4. The writer chain receives the topic, search results, and scraped text. It
   creates a report with an introduction, key findings, conclusion, and sources.
5. The report is saved beside `pipeline.py` as `research_report.md`.
6. The critic chain evaluates the report. Its critique is printed and included
   in the returned state; it is not currently written to a separate file.

`build_reader_agent()` is available in `agents.py`, but the current pipeline
scrapes URLs directly instead of asking that agent to choose and scrape them.

## Setup

Use Python and install the dependencies from the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root with the required service keys:

```dotenv
TAVILY_API_KEY=your_tavily_api_key
NVIDIA_API_KEY=your_nvidia_api_key
```

Keep `.env` private and do not commit real API keys.

## Run

From the project root, activate the virtual environment and run:

```bash
python pipeline.py
```

Enter a topic when prompted. On success, the pipeline prints the research and
critique and writes `research_report.md`. Each successful run replaces the
previous report.

## Pipeline return value

`run_research_pipeline(topic)` returns a dictionary with these keys:

- `search_results`: search-tool results and the search agent's final response.
- `scraped_content`: extracted text grouped by source URL.
- `report`: the generated report text.
- `report_path`: the path where the report was saved.
- `critic_report`: the critic chain's evaluation.

The pipeline raises an error if it cannot find scrapeable URLs or if the writer
returns an empty report. Individual pages can still fail to load or provide
readable content; scraper errors are included with their source in
`scraped_content`.

## Notes for future changes

- Preserve the source URLs from the search tool output; relying only on an
  LLM-generated summary can lose the URLs needed for scraping and citations.
- The generated report is the writer's output. The critic currently reviews
  that report but does not revise it.
- The dependency list includes packages for broader capabilities that are not
  part of the current root-level research pipeline.
