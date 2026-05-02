from abc import abstractmethod
from typing import Any, AsyncIterator, Iterator, Optional, Union

from langchain_core.language_models import BaseLanguageModel
from langchain_core.output_parsers import BaseOutputParser, StrOutputParser
from langchain_core.runnables import Runnable

from .base import BaseTemplate

QueryType = Union[dict, str, None]


class ChainTemplate(BaseTemplate):
    """LCEL 기반 체인 템플릿.

    설계 의도:
    - 자식 클래스는 `_set_prompt`만 구현하면 sync/async/stream/batch 전 인터페이스를
      자동으로 얻는다.
    - RAG처럼 체인 모양 자체를 바꿔야 하는 경우 `_make_chain`을 오버라이드한다.
    - VLM처럼 입력 메시지 모양만 바꾸는 경우 `_set_prompt`만 오버라이드한다.
    """

    def __init__(
        self,
        llm: BaseLanguageModel,
        template: Any = "",
        parser: Optional[BaseOutputParser] = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        self.llm = llm
        self.template = template
        self.parser = parser or StrOutputParser()
        self.prompt = self._set_prompt()

    @abstractmethod
    def _set_prompt(self) -> Runnable:
        """프롬프트 컴포넌트 생성. PromptTemplate, ChatPromptTemplate, RunnableLambda 등."""

    def _make_chain(self) -> Runnable:
        """기본 체인 합성: prompt | llm | parser."""
        return self.prompt | self.llm | self.parser

    def invoke(self, query: QueryType = None, **config: Any) -> Any:
        return self._make_chain().invoke(
            query if query is not None else {},
            config=self._runnable_config(**config),
        )

    async def ainvoke(self, query: QueryType = None, **config: Any) -> Any:
        return await self._make_chain().ainvoke(
            query if query is not None else {},
            config=self._runnable_config(**config),
        )

    def stream(self, query: QueryType = None, **config: Any) -> Iterator[Any]:
        yield from self._make_chain().stream(
            query if query is not None else {},
            config=self._runnable_config(**config),
        )

    async def astream(
        self, query: QueryType = None, **config: Any
    ) -> AsyncIterator[Any]:
        async for chunk in self._make_chain().astream(
            query if query is not None else {},
            config=self._runnable_config(**config),
        ):
            yield chunk

    def batch(self, queries: list[Any], **config: Any) -> list[Any]:
        return self._make_chain().batch(
            queries, config=self._runnable_config(**config)
        )

    async def abatch(self, queries: list[Any], **config: Any) -> list[Any]:
        return await self._make_chain().abatch(
            queries, config=self._runnable_config(**config)
        )
