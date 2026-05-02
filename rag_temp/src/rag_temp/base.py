from abc import abstractmethod
from typing import Any

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable, RunnablePassthrough
from langchain_core.vectorstores import VectorStore

from ai_core import ChainTemplate


class RAGTemplate(ChainTemplate):
    """vector store에서 문서를 검색해 컨텍스트로 주입하는 RAG 체인.

    설계 의도:
    - 자식 클래스는 `_set_retriever`만 구현하면 끝 (어떤 retriever를 쓸지).
    - 프롬프트는 system + human(컨텍스트+질문) 기본형이 깔려 있고, 필요시 오버라이드.
    - invoke는 질문 문자열을 받아 자동으로 컨텍스트 검색 → 합성 → 생성한다.

    사용 예:
        rag = SimpleRAG(llm=..., template="...", vector_store=vs)
        rag.invoke("RAG가 뭐야?")
    """

    def __init__(self, vector_store: VectorStore, **kwargs: Any) -> None:
        self.vector_store = vector_store
        super().__init__(**kwargs)

    def _set_prompt(self) -> Runnable:
        return ChatPromptTemplate.from_messages(
            [
                ("system", self.template),
                ("human", "참고 문서:\n{context}\n\n질문: {question}"),
            ]
        )

    @abstractmethod
    def _set_retriever(self) -> Runnable:
        """retriever 구성 — 자식 클래스에서 검색 전략 결정."""

    def _make_chain(self) -> Runnable:
        retriever = self._set_retriever()
        return (
            {"context": retriever, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | self.parser
        )
