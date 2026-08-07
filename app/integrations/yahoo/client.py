import httpx

BASE_URL = "https://fantasysports.yahooapis.com/fantasy/v2"


class YahooFantasyClient:
    def __init__(self, access_token: str):
        self._access_token = access_token

    def get(self, resource_path: str) -> dict:
        url = f"{BASE_URL}/{resource_path}"
        headers = {"Authorization": f"Bearer {self._access_token}"}
        response = httpx.get(url, headers=headers, params={"format": "json"})
        response.raise_for_status()
        return response.json()
