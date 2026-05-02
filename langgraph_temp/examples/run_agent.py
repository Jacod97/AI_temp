from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

from ai_core import Settings
from langgraph_temp import ReactAgent


@tool
def add(a: int, b: int) -> int:
    """두 정수를 더한다."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """두 정수를 곱한다."""
    return a * b


def main() -> None:
    settings = Settings()
    agent = ReactAgent(
        llm=ChatOpenAI(
            model=settings.model_name,
            temperature=settings.temperature,
            api_key=settings.openai_api_key,
        ),
        tools=[add, multiply],
        system_prompt="당신은 산술 도구를 사용해 답하는 어시스턴트입니다.",
        settings=settings,
    )

    result = agent.invoke(
        {"messages": [("user", "3 더하기 5에 7을 곱하면 얼마야?")]}
    )
    print(result["messages"][-1].content)
    print("\n== usage ==")
    print(agent.usage())


if __name__ == "__main__":
    main()
