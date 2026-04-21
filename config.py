from dataclasses import dataclass


@dataclass
class Settings:
    secret_key: str = "supersecretkey"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    product_cache_ttl_seconds: int = 30


settings = Settings()