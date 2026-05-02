from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from ai_core import ChainTemplate


class SimpleChain(ChainTemplate):
    """단일 시스템 프롬프트 + 사용자 입력 체인.

    사용 예:
        chain = SimpleChain(llm=ChatOpenAI(...), template="당신은 ...")
        chain.invoke({"input": "질문"})
        for chunk in chain.stream({"input": "질문"}): ...

    template은 시스템 프롬프트 문자열, 사용자 입력은 invoke 시 {"input": "..."}로 전달.
    """

    def _set_prompt(self) -> Runnable:
        return ChatPromptTemplate.from_messages(
            [
                ("system", self.template),
                ("human", "{input}"),
            ]
        )
