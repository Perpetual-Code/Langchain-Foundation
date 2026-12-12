from langgraph.types import Send

from app.helper import create_tiny_fish
from app.state import FetchDataState, WebResearchState

tinyfish = create_tiny_fish()


def dispatch_fetches(state: WebResearchState):

    return [Send("fetch_one_url", {"url": url}) for url in state["top_k_urls"]]


def fetch_one_url(state: FetchDataState):
    url = state["url"]

    response = tinyfish.fetch.get_contents(urls=[url])
    if response.results:
        for r in response.results:
            data = {"title": r.title, "url": r.final_url, "contents": r.text}
    else:
        data = {"title": "No data", "url": url, "contents": "No data received"}
    return {"urls_data": [data]}
