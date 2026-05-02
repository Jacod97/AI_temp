# langchain_temp

LCEL 기반 단순 LLM 체인 템플릿. `ai_core.ChainTemplate`을 상속해서 sync/async/stream/batch 인터페이스를 자동으로 얻는다.

## 구조

```
langchain_temp/
  src/langchain_temp/
    simple.py         # SimpleChain — system + human 메시지 체인
  examples/
    run_simple.py
  prompts/
    qa.txt
  .env.example
  pyproject.toml
```

## 시작하기

```bash
cp .env.example .env
# .env에 OPENAI_API_KEY 채우기
uv sync
uv run python examples/run_simple.py
```

## 새 체인 만들기

`ChainTemplate`을 상속해서 `_set_prompt`만 구현하면 된다.

```python
from ai_core import ChainTemplate
from langchain_core.prompts import ChatPromptTemplate

class MyChain(ChainTemplate):
    def _set_prompt(self):
        return ChatPromptTemplate.from_messages([
            ("system", self.template),
            ("human", "{question}\n\n맥락: {context}"),
        ])
```

체인의 형태를 바꾸고 싶으면 `_make_chain`을 오버라이드 (예: `prompt | llm | parser` 외 구조).
