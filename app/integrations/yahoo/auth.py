import base64

import httpx

from app import config

AUTHORIZE_URL = "https://api.login.yahoo.com/oauth2/request_auth"
TOKEN_URL = "https://api.login.yahoo.com/oauth2/get_token"


def get_authorize_url() -> str:
    params = {
        "client_id": config.YAHOO_CLIENT_ID,
        "redirect_uri": config.YAHOO_REDIRECT_URI,
        "response_type": "code",
        "language": "en-us",
    }
    query = "&".join(f"{k}={v}" for k, v in params.items())
    return f"{AUTHORIZE_URL}?{query}"


def _basic_auth_header() -> dict:
    pair = f"{config.YAHOO_CLIENT_ID}:{config.YAHOO_CLIENT_SECRET}"
    b64 = base64.b64encode(pair.encode()).decode()
    return {
        "Authorization": f"Basic {b64}",
        "Content-Type": "application/x-www-form-urlencoded",
    }


def exchange_code_for_token(code: str) -> dict:
    data = {
        "grant_type": "authorization_code",
        "redirect_uri": config.YAHOO_REDIRECT_URI,
        "code": code,
    }
    response = httpx.post(TOKEN_URL, headers=_basic_auth_header(), data=data)
    response.raise_for_status()
    return response.json()


def refresh_access_token(refresh_token: str) -> dict:
    data = {
        "grant_type": "refresh_token",
        "redirect_uri": config.YAHOO_REDIRECT_URI,
        "refresh_token": refresh_token,
    }
    response = httpx.post(TOKEN_URL, headers=_basic_auth_header(), data=data)
    response.raise_for_status()
    return response.json()
