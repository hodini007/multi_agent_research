import os

import streamlit as st
from dotenv import load_dotenv

from pipeline import run_research_pipeline


load_dotenv()

st.set_page_config(
    page_title="Multi-Agent Research",
    page_icon=":books:",
    layout="wide",
)

st.title("Multi-Agent Research")
st.caption("Search, scrape, write, and critique a research report.")


def has_api_configuration() -> bool:
    return bool(os.getenv("MISTRAL_API_KEY") and os.getenv("TAVILY_API_KEY"))


with st.sidebar:
    st.header("Configuration")
    st.text_input(
        "Mistral model",
        value=os.getenv("MISTRAL_MODEL", "mistral-small-latest"),
        disabled=True,
    )
    st.write(
        "API keys: "
        + ("configured" if has_api_configuration() else "missing")
    )


topic = st.text_area(
    "Research topic",
    placeholder="Example: The impact of solid-state batteries on electric vehicles",
    height=100,
)

run_research = st.button(
    "Run research",
    type="primary",
    disabled=not topic.strip(),
)

if run_research:
    if not has_api_configuration():
        st.error("Configure MISTRAL_API_KEY and TAVILY_API_KEY in the .env file.")
        st.stop()

    progress = st.status("Starting research pipeline...", expanded=True)

    def update_progress(message: str) -> None:
        progress.update(label=message, state="running")

    try:
        with st.spinner("Running the research agents..."):
            result = run_research_pipeline(topic.strip(), update_progress)
        progress.update(label="Research complete.", state="complete")
    except Exception as exc:
        progress.update(label="Research failed.", state="error")
        st.error(f"The pipeline could not complete: {exc}")
        st.stop()

    report_tab, search_tab, scraped_tab, critic_tab = st.tabs(
        ["Report", "Search Results", "Scraped Content", "Critique"]
    )

    with report_tab:
        st.markdown(result["report"])
        st.download_button(
            "Download report",
            data=result["report"],
            file_name="research-report.md",
            mime="text/markdown",
        )

    with search_tab:
        st.markdown(result["search_results"])

    with scraped_tab:
        st.markdown(result["scraped_content"])

    with critic_tab:
        st.markdown(result["feedback"])
