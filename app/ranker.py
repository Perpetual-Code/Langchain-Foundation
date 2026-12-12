from collections import defaultdict
from itertools import chain

from app.state import WebSearchState


# MERGE RESULTS
def merge_results(state: WebSearchState):
    tavily_results = state["tavily_results"]
    tinyfish_results = state["tinyfish_results"]
    grouped = defaultdict(list)
    for item in chain(tinyfish_results, tavily_results):
        grouped[item["domain"]].append(item)

    return {"merged_results": grouped}


# RANK RESULTS
def ranked_results(state: WebSearchState):
    smallest_rank_list = defaultdict(list)
    grouped = state["merged_results"]

    for key, val in grouped.items():
        tinyfish_pick = ""
        tavily_pick = ""
        tinyfish_smallest_rank = float("inf")
        tavily_smallest_rank = float("inf")
        for i in range(len(val)):
            if (
                val[i]["source"] == "tinyfish"
                and val[i]["position"] < tinyfish_smallest_rank
            ):
                tinyfish_smallest_rank = val[i]["position"]
                tinyfish_pick = val[i]

            if (
                val[i]["source"] == "tavily"
                and val[i]["position"] < tavily_smallest_rank
            ):
                tavily_smallest_rank = val[i]["position"]
                tavily_pick = val[i]

        if tinyfish_smallest_rank == float("inf"):
            tinyfish_pick = {
                "url": "",
                "source": "tinyfish",
                "domain": key,
                "position": 0,
                "title": "",
                "query": "",
            }
        smallest_rank_list[key].append(tinyfish_pick)

        if tavily_smallest_rank == float("inf"):
            tavily_pick = {
                "url": "",
                "source": "tavily",
                "domain": key,
                "position": 0,
                "title": "",
                "query": "",
            }

        smallest_rank_list[key].append(tavily_pick)

    return {"smallest_rank_list": smallest_rank_list}


def rrf(state: WebSearchState):
    SMOOTHING_FACTOR: int = 60
    smallest_rank_list = state["smallest_rank_list"]

    rrf_domains = defaultdict(list)

    for key, val in smallest_rank_list.items():
        tinyfish_rank = ""
        tavily_rank = ""
        tinyfish_rrf = ""
        tavily_rrf = ""
        rrf = ""
        if val[0]["position"] != 0:
            tinyfish_rank = int(val[0]["position"])
            tinyfish_rrf = 1 / (SMOOTHING_FACTOR + tinyfish_rank)
        if val[1]["position"] != 0:
            tavily_rank = int(val[1]["position"])
            tavily_rrf = 1 / (SMOOTHING_FACTOR + tavily_rank)

        rrf = sum(x for x in (tinyfish_rrf, tavily_rrf) if isinstance(x, (int, float)))

        rrf_domains[key].append(round(rrf, 5))

    top_5 = sorted(rrf_domains.items(), key=lambda x: x[1], reverse=True)[:5]
    top_5_urls = []
    for item in top_5:
        key = item[0]
        for entry in smallest_rank_list[key]:
            url = entry.get("url")
            if url:
                top_5_urls.append(url)
                break
    return {"top_k_results": top_5, "top_k_urls": top_5_urls}
