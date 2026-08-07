import httpx

from app import config


def send_message(content: str) -> None:
    if not config.DISCORD_WEBHOOK_URL:
        raise RuntimeError("DISCORD_WEBHOOK_URL is not configured")
    response = httpx.post(config.DISCORD_WEBHOOK_URL, json={"content": content})
    response.raise_for_status()
