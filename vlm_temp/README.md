# vlm_temp

Vision LLM(이미지 입력) 체인 템플릿. `ai_core.ChainTemplate`을 상속해 `_set_prompt`만 이미지 메시지 빌더로 오버라이드한다.

## 구조

```
vlm_temp/
  src/vlm_temp/
    base.py         # VLMTemplate(ChainTemplate)
    encoders.py     # encode_image — base64 + 표준 MIME (image/jpeg)
  examples/
    run_vlm.py
  prompts/
    vlm.txt
  .env.example
  pyproject.toml
```

## 시작하기

```bash
cp .env.example .env       # vision 가능 모델(gpt-4o-mini 등) 사용 권장
uv sync
uv run python examples/run_vlm.py
```

## 입력 형식

VLMTemplate은 invoke 시 다음 dict를 받는다:

```python
{
    "img_paths": ["a.jpg"],           # 단일도 길이 1짜리 리스트
    "text": "이 이미지를 묘사해줘",    # 선택
}
```

지원 확장자: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`. 그 외는 PNG로 폴백.

## 옵션

- `detail`: `"low"` | `"high"` | `"auto"` — 토큰/품질 트레이드오프

## 상속 흐름

```
ChainTemplate (ai_core)
└── VLMTemplate     ← _set_prompt를 image_url 메시지 빌더로 오버라이드
```
