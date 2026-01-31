from abc import abstractmethod
from typing import Any
from langchain_core.runnables import RunnablePassthrough


class RAG:
    def __init__(self, template: str, parser: Any, llm: Any, vector_db: Any):
        self.template = template
        self.parser = parser
        self.llm = llm
        self.vector_db = vector_db

        self.prompt = self._set_prompt()

    @abstractmethod
    def _set_prompt(self):
        """Prompt 템플릿 생성"""
        pass

    def _set_retriever(self, **kwarg) -> Any:
        """vector_db를 받아 retriever 생성"""
        retriever = self.vector_db.as_retriever(
            search_type = "mmr",
            search_kwargs = kwarg
        )
        return retriever

    def _make_chain(self, retriever):
        """RAG 체인 생성"""
        return (
            {"context": retriever, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | self.parser
        )

    def invoke(self, query: str, **kwarg):
        """체인 실행"""
        retriever = self._set_retriever(**kwarg)
        chain = self._make_chain(retriever)
        return chain.invoke(query)
