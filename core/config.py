import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://stroicentr.info")
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = os.getenv("HEADLESS", "true").lower() == "true"
    timeout_ms: int = int(os.getenv("TIMEOUT_MS", "15000"))
    auth_login: str = os.getenv("AUTH_LOGIN", "")
    auth_password: str = os.getenv("AUTH_PASSWORD", "")
    order_name: str = os.getenv("ORDER_NAME", "")
    order_phone: str = os.getenv("ORDER_PHONE", "")
    order_email: str = os.getenv("ORDER_EMAIL", "")


settings = Settings()

