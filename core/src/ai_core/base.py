from abc import ABC
from typing import Any, Optional

from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.runnables import RunnableConfig

from .callbacks import TokenUsageCallback
from .config import Settings


class BaseTemplate(ABC):
    """모든 템플릿(LCEL 체인, LangGraph 그래프)이 공유하는 최상위 베이스.

    - settings: pydantic-settings 기반 환경 설정
    - callbacks: 토큰 사용량 추적 콜백을 항상 포함, 사용자 콜백을 추가로 결합
    - _runnable_config: invoke/stream에 넘길 RunnableConfig 빌더
    """

    def __init__(
        self,
        settings: Optional[Settings] = None,
        callbacks: Optional[list[BaseCallbackHandler]] = None,
    ) -> None:
        self.settings = settings or Settings()
        self.token_callback = TokenUsageCallback()
        self.callbacks: list[BaseCallbackHandler] = [
            self.token_callback,
            *(callbacks or []),
        ]

    def _runnable_config(self, **configurable: Any) -> RunnableConfig:
        return RunnableConfig(
            configurable=configurable,
            callbacks=self.callbacks,
        )

    def usage(self) -> dict[str, int]:
        """누적된 토큰 사용량 스냅샷."""
        return self.token_callback.snapshot()

    def reset_usage(self) -> None:
        self.token_callback.reset()
