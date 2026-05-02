from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """공통 LLM 설정. 프로젝트 루트의 .env에서 자동 로드된다.

    각 템플릿이 그대로 쓰거나 상속해서 필드를 추가할 수 있다.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    model_name: str = "gpt-4o-mini"
    temperature: float = 0.0
    max_tokens: Optional[int] = None

    langsmith_tracing: bool = False
    langsmith_api_key: Optional[str] = None
    langsmith_project: Optional[str] = None
