from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "agentic-rag"
    corpus_dir: Path = Path("data/corpus")
    top_k: int = 4
    chunk_size: int = 500
    chunk_overlap: int = 80
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    grounding_threshold: float = 0.25

    @property
    def llm_enabled(self) -> bool:
        return bool(self.openai_api_key)


@lru_cache
def get_settings() -> Settings:
    key = os.environ.get("OPENAI_API_KEY")
    return Settings(openai_api_key=key or None)
