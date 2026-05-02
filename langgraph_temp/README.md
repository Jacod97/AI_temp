# langgraph_temp

LangGraph 기반 상태형 워크플로/에이전트 템플릿. `ai_core.GraphTemplate`을 상속해 `_build_graph`만 구현하면 sync/async/stream을 자동으로 얻는다.

## 구조

```
langgraph_temp/
  src/langgraph_temp/
    react_agent.py      # ReactAgent — prebuilt ReAct 에이전트 (툴 호출 루프)
    simple_workflow.py  # SimpleWorkflow — 선형 2단계 StateGraph 예시
  examples/
    run_agent.py
  .env.example
  pyproject.toml
```

## 시작하기

```bash
cp .env.example .env
uv sync
uv run python examples/run_agent.py
```

## 새 그래프 만들기

`GraphTemplate`을 상속하고 `_build_graph`에서 StateGraph를 구성·compile:

```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
from ai_core import GraphTemplate

class MyState(TypedDict):
    question: str
    answer: str

class MyAgent(GraphTemplate):
    def _build_graph(self):
        g = StateGraph(MyState)
        g.add_node("plan", self._plan_node)
        g.add_node("answer", self._answer_node)
        g.add_edge(START, "plan")
        g.add_edge("plan", "answer")
        g.add_edge("answer", END)
        return g.compile()
```

## 상속 흐름

```
GraphTemplate (ai_core)
├── ReactAgent          ← create_react_agent로 컴파일
└── SimpleWorkflow      ← 직접 StateGraph를 구성
```
