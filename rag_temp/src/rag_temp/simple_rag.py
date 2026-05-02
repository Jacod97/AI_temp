from typing import Any, Optional

from langchain_core.runnables import Runnable

from .base import RAGTemplate


class SimpleRAG(RAGTemplate):
    """MMR 검색 기반 단일 retriever RAG.

    `search_kwargs`로 k, fetch_k, lambda_mult 등을 제어 가능.
    """

    def __init__(
        self,
        search_kwargs: Optional[dict[str, Any]] = None,
        **kwargs: Any,
    ) -> None:
        self.search_kwargs = search_kwargs or {"k": 4, "fetch_k": 20}
        super().__init__(**kwargs)

    def _set_retriever(self) -> Runnable:
        return self.vector_store.as_retriever(
            search_type="mmr",
            search_kwargs=self.search_kwargs,
        )
