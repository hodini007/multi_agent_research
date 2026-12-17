from agents import (
    build_search_agent,
    build_scrape_agent,
    writer_chain,
    critic_chain,
)
from collections.abc import Callable


def run_research_pipeline(
    topic: str,
    progress_callback: Callable[[str], None] | None = None,
) -> dict:
    def update(message: str) -> None:
        print(message)
        if progress_callback:
            progress_callback(message)

    state = {}

    #search agent working
    update("Step 1/4: Searching for recent, reliable sources...")

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = search_result['messages'][-1].content

    update("Step 2/4: Selecting and scraping a relevant source...")

    #step 2 - reader agent
    reader_agent = build_scrape_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content

    update("Step 3/4: Writing the research report...")

    #step 3 - writer chain
    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })

    update("Step 4/4: Critiquing the report...")

    #critic report

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    update("Research complete.")

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)
