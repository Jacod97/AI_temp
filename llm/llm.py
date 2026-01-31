from abc import ABC, abstractmethod
from typing import Any, Optional
from langchain_core.runnables import RunnableConfig


class LCEL(ABC):
    def __init__(self, template: str, parser: Any, llm: Any):
        self.template = template
        self.parser = parser
        self.llm = llm

        self.prompt = self._set_prompt()

    def _set_cfg(self, **kwargs):
        """RunnableConfig 설정 생성"""
        return RunnableConfig(configurable=kwargs)

    @abstractmethod
    def _set_prompt(self):
        """Prompt 템플릿 생성"""
        pass

    def _make_chain(self):
        """Chain 생성"""
        return self.prompt | self.llm | self.parser

    def invoke(self, query: Optional[dict] = None):
        """사용자 질문에 답변"""
        chain = self._make_chain()
        
        if query is None:
            return chain.invoke({})
        return chain.invoke(query)