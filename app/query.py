from app.state import OverallState

# CREATE QUERY
SEARCH_QUERY_WRITER = """You are an expert in search engine optimization.You are tasked with writing precise  keyword focused search queries to get accurate search results.
Instructions:
    1.Write a search search query for finding competitors of the business {business_name}, located in the {location}  {zipcode} and this business focuses in the niche {niche}.
    2.This is the structure of the each query"{niche} {location} {zipcode}", "{niche} companies {location} {zipcode}", "{niche} contractors {location} {zipcode}"
    
    3. The search queries must a single bulleted list  of 3 queries and must contain only the search query
    4. No special characters in the queries
    5. The search queries should be keywords focused like a real human
"""


# Create Query Node
def create_search_query(state: OverallState):
    niche = state["niche"]
    location = state["location"]
    zipcode = state["zipcode"]
    search_queries_format = [
        "{niche} {location} {zipcode}",
        "{niche} companies {location} {zipcode}",
        "{niche} contractors {location} {zipcode}",
    ]

    search_queries = []

    for query in search_queries_format:
        search_queries.append(
            query.format(location=location, zipcode=zipcode, niche=niche)
        )
    return {"search_queries": search_queries}
