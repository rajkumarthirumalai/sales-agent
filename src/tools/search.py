import requests
from src.config import SERPER_API_KEY

def search_google(query: str) -> dict:
    """
    Searches Google using the Serper API.
    """
    url = "https://google.serper.dev/search"
    payload = {"q": query}
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers
    )

    response.raise_for_status()
    return response.json()
