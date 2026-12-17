# Multi-Agent Research

A Streamlit application that uses LangChain agents and Mistral AI to search the web,
scrape a relevant source, write a research report, and critique the result.

## Features

- Tavily web search
- Public web-page scraping
- Mistral-powered research writing
- Constructive report critique
- Streamlit tabs for report, sources, scraped content, and feedback
- Markdown report download

## Requirements

- Python 3.10 or newer
- A Mistral API key
- A Tavily API key

## Setup

From the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create or update `.env`:

```env
MISTRAL_API_KEY=your-mistral-api-key
TAVILY_API_KEY=your-tavily-api-key
MISTRAL_MODEL=mistral-small-latest
```

## Run the Streamlit app

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit, enter a topic, and select **Run research**.

## Run the original CLI pipeline

```bash
python pipeline.py
```

## Project files

- `app.py` - Streamlit interface
- `pipeline.py` - Multi-step research workflow
- `agents.py` - Mistral model, agents, and report prompts
- `tools.py` - Tavily search and web scraping tools
- `requirements.txt` - Python dependencies
