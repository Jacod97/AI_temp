from typing import Any, Optional, Sequence

from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from langgraph.graph.state import CompiledStateGraph
from langgraph.prebuilt import create_react_agent

from ai_core import GraphTemplate


class ReactAgent(GraphTemplate):
    """LangGraph prebuilt ReAct 에이전트.

    툴 호출 루프(LLM이 툴을 부르고, 결과를 받아 다시 추론)를 그대로 활용한다.

    사용 예:
        agent = ReactAgent(llm=ChatOpenAI(...), tools=[my_tool], system_prompt="...")
        result = agent.invoke({"messages": [("user", "질문")]})
        print(result["messages"][-1].content)
    """

    def __init__(
        self,
        llm: BaseChatModel,
        tools: Sequence[BaseTool],
        system_prompt: Optional[str] = None,
        **kwargs: Any,
    ) -> None:
        self.llm = llm
        self.tools = list(tools)
        self.system_prompt = system_prompt
        super().__init__(**kwargs)

    def _build_graph(self) -> CompiledStateGraph:
        return create_react_agent(
            model=self.llm,
            tools=self.tools,
            prompt=self.system_prompt,
        )
