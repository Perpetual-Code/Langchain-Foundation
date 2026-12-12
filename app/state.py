from collections import defaultdict
from operator import add
from typing import Annotated, TypedDict


class OverallState(TypedDict):
    business_name: str
    business_url: str
    niche: str
    location: str
    zipcode: str
    search_queries: list
    top_k_results: list[tuple[str, list]]
    top_k_urls: list[tuple[str, str]]
    urls_data: Annotated[list, add]


class WebSearchState(TypedDict):
    business_url: str
    search_queries: list
    tavily_results: list
    tinyfish_results: list
    merged_results: defaultdict[str, list[dict]]
    smallest_rank_list: defaultdict[str, list[dict]]
    top_k_results: list[tuple[str, list]]
    top_k_urls: list[str]


class WebResearchState(TypedDict):
    top_k_results: list[tuple[str, list]]
    top_k_urls: list[str]
    urls_data: Annotated[list, add]


class FetchDataState(TypedDict):
    url: str
