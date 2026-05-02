# AI_temp

현업 AI 프로젝트의 시작점이 되는 파이썬 템플릿 모음. 각 템플릿은 패턴/프레임워크별로 독립된 패키지이며, 공통 베이스는 `core/`(=`ai-core`)에서 상속받는다.

## 템플릿

| 폴더 | 패키지 | 용도 | 핵심 클래스 |
|---|---|---|---|
| `core/` | `ai-core` | 공통 베이스 (모든 템플릿이 의존) | `BaseTemplate`, `ChainTemplate`, `GraphTemplate`, `Settings`, `TokenUsageCallback` |
| `langchain_temp/` | `langchain-temp` | LCEL 기반 단순 체인 | `SimpleChain` |
| `rag_temp/` | `rag-temp` | 검색 증강 생성(RAG) | `RAGTemplate`, `SimpleRAG` |
| `langgraph_temp/` | `langgraph-temp` | 상태형 워크플로/에이전트 | `ReactAgent`, `SimpleWorkflow` |
| `vlm_temp/` | `vlm-temp` | 이미지 입력 vision 체인 | `VLMTemplate` |

## 상속 트리

```
BaseTemplate (ABC)                       config / callbacks / runnable_config
├── ChainTemplate (ABC)                  invoke / ainvoke / stream / astream / batch
│   ├── SimpleChain                      langchain_temp
│   ├── RAGTemplate (ABC)                _make_chain 오버라이드
│   │   └── SimpleRAG                    rag_temp
│   └── VLMTemplate                      _set_prompt를 image 메시지로
└── GraphTemplate (ABC)                  StateGraph 컴파일 + invoke/stream
    ├── ReactAgent                       langgraph_temp
    └── SimpleWorkflow                   langgraph_temp
```

원칙:
- 자식 클래스는 **하나의 메서드**만 구현하면 된다 (`_set_prompt`, `_set_retriever`, `_build_graph` 중 하나).
- 체인 모양 자체를 바꾸려면 `_make_chain`을 오버라이드.
- sync/async/stream/batch 인터페이스는 부모가 자동 제공.

## 디렉터리 구조

```
AI_temp/
  pyproject.toml             # uv workspace 루트
  .gitignore
  README.md
  core/
    src/ai_core/             # BaseTemplate, ChainTemplate, GraphTemplate, ...
    pyproject.toml
    README.md
  langchain_temp/
    src/langchain_temp/
    examples/
    prompts/
    .env.example
    pyproject.toml
    README.md
  rag_temp/
    ... (동일 레이아웃)
  langgraph_temp/
    ...
  vlm_temp/
    ...
```

## 사용

uv workspace로 관리되므로 루트에서 한 번 sync하면 모든 멤버가 같은 venv를 공유한다.

```bash
uv sync                                  # 모든 템플릿 의존성 설치 + ai-core 링크

# 각 템플릿 예제 실행
cp langchain_temp/.env.example langchain_temp/.env  # OPENAI_API_KEY 채우기
uv run python langchain_temp/examples/run_simple.py
uv run python rag_temp/examples/run_rag.py
uv run python langgraph_temp/examples/run_agent.py
uv run python vlm_temp/examples/run_vlm.py
```

각 템플릿을 별도 프로젝트로 떼어 쓰려면 해당 폴더를 복사하고 `core/`도 같이 가져가거나, `ai-core`를 사내 PyPI에 올려 의존하면 된다.

## 새 템플릿 추가하기

1. 루트에 `<name>_temp/` 폴더 생성, 동일 레이아웃 따르기 (`src/<name>_temp/`, `examples/`, `pyproject.toml`, `README.md`).
2. 루트 `pyproject.toml`의 `[tool.uv.workspace].members`에 폴더명 추가.
3. `pyproject.toml`에 `ai-core = { workspace = true }`로 의존성 선언.
4. `BaseTemplate` / `ChainTemplate` / `GraphTemplate` 중 적절한 것 상속.
