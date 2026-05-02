# rag_temp

검색 증강 생성(RAG) 체인 템플릿. `ai_core.ChainTemplate`을 상속하면서 `_make_chain`을 오버라이드해 retriever를 컨텍스트로 주입한다.

## 구조

```
rag_temp/
  src/rag_temp/
    base.py           # RAGTemplate(ChainTemplate) — _set_retriever 추상화
    simple_rag.py     # SimpleRAG — MMR 검색
  examples/
    run_rag.py        # FAISS in-memory 데모
  prompts/
    rag.txt
  .env.example
  pyproject.toml
```

## 시작하기

```bash
cp .env.example .env
uv sync
uv run python examples/run_rag.py
```

## 새 검색 전략 추가하기

`RAGTemplate`을 상속해 `_set_retriever`만 구현:

```python
from langchain.retrievers import EnsembleRetriever
from rag_temp.base import RAGTemplate

class HybridRAG(RAGTemplate):
    def _set_retriever(self):
        bm25 = ...  # BM25Retriever
        dense = self.vector_store.as_retriever(search_type="mmr")
        return EnsembleRetriever(retrievers=[bm25, dense], weights=[0.5, 0.5])
```

## 상속 흐름

```
ChainTemplate (ai_core)
└── RAGTemplate          ← _make_chain을 컨텍스트 주입형으로 오버라이드
    └── SimpleRAG        ← MMR retriever 구현
```
