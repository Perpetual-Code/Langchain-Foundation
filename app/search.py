from urllib.parse import urlparse

from app.helper import create_tavily, create_tiny_fish
from app.seed_list import domain_names
from app.state import WebSearchState

tinyfish = create_tiny_fish()
tavily = create_tavily()


# TINYFISH SEARCH NODE
def tinyfish_search(state: WebSearchState):
    queries = state["search_queries"]
    business_url = state["business_url"]
    filtered_list = []
    for query in queries:
        seen = {business_url}
        response = tinyfish.search.query(query=query, location="tampa,Fl")
        for r in response.results:
            domain = urlparse(r.url).netloc.replace("www.", "")
            if domain not in seen and domain not in domain_names:
                seen.add(domain)
                filtered_list.append(
                    {
                        "position": r.position,
                        "url": r.url,
                        "title": r.title,
                        "query": query,
                        "domain": domain,
                        "source": "tinyfish",
                    }
                )
    return {"tinyfish_results": filtered_list}


# TAVILY SEARCH NODE
def tavily_search(state: WebSearchState):
    queries = state["search_queries"]
    business_url = state["business_url"]
    filtered_list = []
    # Add the competitors website url in seen

    for query in queries:
        seen = [business_url]
        response = tavily.search(
            query,
            country="united states",
            max_results=5,
            include_images=False,
            language="english",
        )
        # Using enumerate since the response is already ranked in Asc order
        for i, r in enumerate(response["results"], start=1):
            domain = urlparse(r["url"]).netloc.replace("www.", "")
            if domain not in seen and domain not in domain_names:
                seen.append(domain)

                filtered_list.append(
                    {
                        "position": i,
                        "url": r["url"],
                        "title": r["title"],
                        "query": query,
                        "domain": domain,
                        "source": "tavily",
                    }
                )

    return {"tavily_results": filtered_list}
