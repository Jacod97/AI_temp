from typing import Any, Callable, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from ai_core import GraphTemplate


class WorkflowState(TypedDict, total=False):
    """선형 2단계 워크플로의 기본 상태. 자식이 더 풍부한 상태로 교체 가능."""

    input: str
    intermediate: str
    output: str


class SimpleWorkflow(GraphTemplate):
    """선형 2단계 StateGraph 예시. 노드 함수만 외부에서 주입.

    LangGraph로 직접 그래프를 구성하는 방법을 보여주는 최소 템플릿.
    더 복잡한 분기/병렬은 이 패턴을 확장해서 만든다.
    """

    def __init__(
        self,
        step_one: Callable[[WorkflowState], dict[str, Any]],
        step_two: Callable[[WorkflowState], dict[str, Any]],
        **kwargs: Any,
    ) -> None:
        self.step_one = step_one
        self.step_two = step_two
        super().__init__(**kwargs)

    def _build_graph(self) -> CompiledStateGraph:
        graph = StateGraph(WorkflowState)
        graph.add_node("step_one", self.step_one)
        graph.add_node("step_two", self.step_two)
        graph.add_edge(START, "step_one")
        graph.add_edge("step_one", "step_two")
        graph.add_edge("step_two", END)
        return graph.compile()
