import time
from typing import Any


class TTLCache:
    def __init__(self):
        self.store: dict[str, dict[str, Any]] = {}

    def set(self, key: str, value: Any, ttl_seconds: int):
        self.store[key] = {
            "value": value,
            "expires_at": time.time() + ttl_seconds,
        }

    def get(self, key: str):
        item = self.store.get(key)
        if not item:
            return None

        if time.time() > item["expires_at"]:
            del self.store[key]
            return None

        return item["value"]

    def clear(self):
        self.store.clear()