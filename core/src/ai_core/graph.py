from abc import abstractmethod
from typing import Any, AsyncIterator, Iterator, Optional

from langgraph.graph.state import CompiledStateGraph

from .base import BaseTemplate


class GraphTemplate(BaseTemplate):
    """LangGraph StateGraph 기반 템플릿.

    설계 의도:
    - 자식 클래스는 `_build_graph`에서 StateGraph를 구성·compile만 하면 된다.
    - sync/async/stream 인터페이스는 부모가 제공한다.
    - 컴파일 결과는 lazy하게 캐싱된다 (`graph` 프로퍼티).
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._graph: Optional[CompiledStateGraph] = None

    @abstractmethod
    def _build_graph(self) -> CompiledStateGraph:
        """StateGraph를 구성하고 compile 결과를 반환."""

    @property
    def graph(self) -> CompiledStateGraph:
        if self._graph is None:
            self._graph = self._build_graph()
        return self._graph

    def invoke(self, inputs: dict, **config: Any) -> dict:
        return self.graph.invoke(inputs, config=self._runnable_config(**config))

    async def ainvoke(self, inputs: dict, **config: Any) -> dict:
        return await self.graph.ainvoke(
            inputs, config=self._runnable_config(**config)
        )

    def stream(self, inputs: dict, **config: Any) -> Iterator[dict]:
        yield from self.graph.stream(
            inputs, config=self._runnable_config(**config)
        )

    async def astream(self, inputs: dict, **config: Any) -> AsyncIterator[dict]:
        async for chunk in self.graph.astream(
            inputs, config=self._runnable_config(**config)
        ):
            yield chunk
