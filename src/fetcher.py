import requests
from src.utils.file_utils import property_file_reader

config = property_file_reader()

SEMANTIC_SCHOLAR_API = config["ApiIntegration"]["SEMANTIC_SCHOLAR_API"]
TOP_K_PAPERS = int(config["ModelProperties"]["TOP_K_PAPERS"])


def fetch_semantic_scholar(query: str):
    params = {
        "query": query,
        "limit": TOP_K_PAPERS,
        "fields": "title,abstract,url"
    }

    response = requests.get(SEMANTIC_SCHOLAR_API, params=params)
    response.raise_for_status()
    data = response.json()

    papers = [
        {
            "title": p["title"],
            "abstract": p.get("abstract", ""),
            "url": p.get("url", "")
        }
        for p in data.get("data", [])
    ]

    return papers
