# ai-core

모든 AI 템플릿(`langchain_temp`, `rag_temp`, `langgraph_temp`, `vlm_temp`)이 공유하는 베이스 패키지.

## 제공하는 것

| 모듈 | 내용 |
|---|---|
| `base.py` | `BaseTemplate` — settings, callbacks, runnable_config 공통 보유 |
| `chain.py` | `ChainTemplate` — LCEL 기반 체인. `_set_prompt`만 구현하면 sync/async/stream/batch 자동 |
| `graph.py` | `GraphTemplate` — LangGraph StateGraph. `_build_graph`만 구현 |
| `config.py` | `Settings` — pydantic-settings로 `.env` 자동 로드 |
| `callbacks.py` | `TokenUsageCallback` — 토큰/요청 수 누적 |
| `prompts.py` | `load_prompt` — 텍스트 파일 프롬프트 로더 |
| `logging.py` | `setup_logging` — 표준 stdout 로거 |

## 상속 트리

```
BaseTemplate (ABC)
├── ChainTemplate (ABC)        ← _set_prompt 강제
│   ├── SimpleChain            (langchain_temp)
│   ├── RAGTemplate (ABC)      _make_chain 오버라이드  (rag_temp)
│   │   └── SimpleRAG          ← _set_retriever 강제
│   └── VLMTemplate            _set_prompt를 image 메시지로 (vlm_temp)
└── GraphTemplate (ABC)        ← _build_graph 강제
    ├── ReactAgent             (langgraph_temp)
    └── SimpleWorkflow         (langgraph_temp)
```

## 사용

이 패키지는 직접 실행되지 않고, 다른 템플릿이 `ai-core`를 의존성으로 가져와 상속한다.
