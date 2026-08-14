import requests

API_URL = "http://127.0.0.1:8000"


def search_food(query):
    try:
        response = requests.get(
            f"{API_URL}/foods/search",
            params={"query": query},
            timeout=10,
        )

        response.raise_for_status()
        return response.json().get("results", [])

    except requests.RequestException:
        return []


def analyze_meal(meal):
    try:
        response = requests.post(
            f"{API_URL}/nutrition/analyze",
            json={"foods": meal},
            timeout=30,
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as e:
        raise RuntimeError(
            f"Backend request failed: {e}"
        )