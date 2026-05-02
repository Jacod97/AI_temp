from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from ai_core import Settings
from rag_temp import SimpleRAG


def main() -> None:
    settings = Settings()

    docs = [
        Document(
            page_content=(
                "LCEL은 LangChain Expression Language의 약자로, "
                "Runnable 객체를 파이프(|) 연산자로 합성해 체인을 선언적으로 구성한다."
            )
        ),
        Document(
            page_content=(
                "LangGraph는 상태 기반 워크플로와 멀티 에이전트를 위한 프레임워크다. "
                "StateGraph로 노드와 엣지를 정의하고 compile해서 실행한다."
            )
        ),
        Document(
            page_content=(
                "RAG는 Retrieval-Augmented Generation의 약자. "
                "외부 문서를 검색해 LLM 컨텍스트로 주입함으로써 hallucination을 줄인다."
            )
        ),
    ]
    vector_store = FAISS.from_documents(
        docs, OpenAIEmbeddings(api_key=settings.openai_api_key)
    )

    rag = SimpleRAG(
        llm=ChatOpenAI(
            model=settings.model_name,
            temperature=settings.temperature,
            api_key=settings.openai_api_key,
        ),
        template=(
            "아래 참고 문서를 바탕으로 한국어로 답하세요. "
            "문서에 없는 내용은 모른다고 말하세요."
        ),
        vector_store=vector_store,
        search_kwargs={"k": 2, "fetch_k": 5},
        settings=settings,
    )

    print(rag.invoke("RAG가 뭐야?"))
    print("\n== usage ==")
    print(rag.usage())


if __name__ == "__main__":
    main()
