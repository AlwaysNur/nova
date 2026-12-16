import requests

API = "https://en.wikipedia.org/w/rest.php/v1"

HEADERS = {
    "User-Agent": "Nova/1.0.0 (personal assistant)"
}


def wikipedia_search(query: str, limit: int = 5):
    response = requests.get(
        f"{API}/search/page",
        params={"q": query, "limit": limit},
        headers=HEADERS,
        timeout=10
    )
    try:
        response.raise_for_status()
    except requests.HttpError as e:
        return(e)
    
    pages = response.json().get("pages", [])

    return [
        {
            "title": page["title"],
            "description": page.get("description"),
            "excerpt": page.get("excerpt"),
        }
        for page in pages
    ]

def wikipedia_summary(title: str):
    response = requests.get(
        f"https://en.wikipedia.org/api/rest_v1/page/summary/{requests.utils.quote(title, safe='')}",
        headers=HEADERS,
        timeout=10
    )
    
    try:
        response.raise_for_status()
    except requests.HttpError as e:
        return(e)
    
    page = response.json()

    return {
        "title": page.get("title"),
        "description": page.get("description"),
        "extract": page.get("extract"),
        "url": page.get("content_urls", {}).get("desktop", {}).get("page"),
    }