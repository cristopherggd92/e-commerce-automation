from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env", override=False)


@dataclass(frozen=True)
class Settings:
    base_url: str
    user_email: str | None
    user_password: str | None
    timeout_ms: float

    @property
    def has_credentials(self) -> bool:
        return bool(self.user_email and self.user_password)


def _normalize_base_url(url: str) -> str:
    return url if url.endswith("/") else f"{url}/"


settings = Settings(
    base_url=_normalize_base_url(os.getenv("BASE_URL", "https://rahulshettyacademy.com/api/ecom/")),
    user_email=os.getenv("USER_EMAIL"),
    user_password=os.getenv("USER_PASSWORD"),
    timeout_ms=float(os.getenv("REQUEST_TIMEOUT_MS", "30000")),
)
