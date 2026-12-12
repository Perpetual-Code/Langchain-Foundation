from contextlib import ExitStack

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from app.fetch import dispatch_fetches, fetch_one_url
from app.helper import get_store
from app.query import create_search_query
from app.ranker import merge_results, ranked_results, rrf
from app.search import tavily_search, tinyfish_search
from app.state import OverallState, WebResearchState, WebSearchState

stack = ExitStack()
store = stack.enter_context(get_store())


# CREATE QUERY & WEBSEARCH GRAPH
def web_fetch():
    web_fetch_builder = StateGraph(WebResearchState)
    web_fetch_builder.add_node("fetch_one_url", fetch_one_url)
    web_fetch_builder.add_conditional_edges(START, dispatch_fetches, ["fetch_one_url"])
    web_fetch_builder.add_edge("fetch_one_url", END)
    web_fetch_graph = web_fetch_builder.compile()

    return web_fetch_graph


# WEBSEARCH GRAPH
def websearch_graph():
    webSearch_builder = StateGraph(WebSearchState)
    webSearch_builder.add_node("tinyfish_search", tinyfish_search)
    webSearch_builder.add_node("tavily_search", tavily_search)
    webSearch_builder.add_node("merge_results", merge_results)
    webSearch_builder.add_node("ranked_results", ranked_results)
    webSearch_builder.add_node("rrf", rrf)
    webSearch_builder.add_edge(START, "tinyfish_search")
    webSearch_builder.add_edge(START, "tavily_search")
    webSearch_builder.add_edge("tinyfish_search", "merge_results")
    webSearch_builder.add_edge("tavily_search", "merge_results")
    webSearch_builder.add_edge("merge_results", "ranked_results")
    webSearch_builder.add_edge("ranked_results", "rrf")
    webSearch_builder.add_edge("rrf", END)
    websearch_graph = webSearch_builder.compile()

    return websearch_graph


# MAIN GRAPH
def main_graph():
    builder = StateGraph(OverallState)
    builder.add_node("create_search_query", create_search_query)
    builder.add_node("websearch", websearch_graph())
    builder.add_node("web_fetch_graph", web_fetch())
    builder.add_edge(START, "create_search_query")
    builder.add_edge("create_search_query", "websearch")
    builder.add_edge("websearch", "web_fetch_graph")
    builder.add_edge("web_fetch_graph", END)
    graph = builder.compile(checkpointer=InMemorySaver(), store=store)

    return graph
