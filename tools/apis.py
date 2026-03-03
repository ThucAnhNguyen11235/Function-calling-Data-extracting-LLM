import requests

def get_joke(category: str = "Any"):
    """
    Fetch a safe two-part joke from JokeAPI.
    """
    url = f"https://v2.jokeapi.dev/joke/{category}?safe-mode&type=twopart"
    response = requests.get(url, timeout=20)
    data = response.json()

    return {
        "setup": data.get("setup", ""),
        "delivery": data.get("delivery", "")
    }