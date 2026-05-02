from langchain_openai import ChatOpenAI

from ai_core import Settings
from langchain_temp import SimpleChain


def main() -> None:
    settings = Settings()
    llm = ChatOpenAI(
        model=settings.model_name,
        temperature=settings.temperature,
        api_key=settings.openai_api_key,
    )

    chain = SimpleChain(
        llm=llm,
        template="당신은 친절한 한국어 어시스턴트입니다. 간결하게 답하세요.",
        settings=settings,
    )

    print("== invoke ==")
    print(chain.invoke({"input": "LCEL이 뭔지 한 줄로 설명해줘."}))

    print("\n== stream ==")
    for chunk in chain.stream({"input": "LangChain의 장점 3가지"}):
        print(chunk, end="", flush=True)
    print()

    print("\n== batch ==")
    print(
        chain.batch(
            [
                {"input": "1+1은?"},
                {"input": "파이썬에서 list comprehension 한 줄 예시"},
            ]
        )
    )

    print("\n== usage ==")
    print(chain.usage())


if __name__ == "__main__":
    main()
