import requests
from rich.console import Console

console = Console()

# endpoint
API_URL = "https://jsonplaceholder.typicode.com/comments"

def fetch_comments(limit=5):
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()
        console.print(type(data))
        console.print(type(data[0]))
        return data[:limit]
    except requests.RequestException as e:
        console.print(f"API error: {e}")
        return []