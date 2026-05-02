from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import Runnable, RunnableLambda

from ai_core import ChainTemplate

from .encoders import encode_image


class VLMTemplate(ChainTemplate):
    """이미지 입력을 처리하는 vision LLM 체인.

    invoke 시 inputs 형식:
        {"img_paths": ["a.jpg", "b.png"], "text": "선택적 질문/지시"}

    단일 이미지의 경우도 `img_paths`에 길이 1짜리 리스트로 전달한다.
    `detail`(low/high/auto)을 지정해 비용/정확도 트레이드오프 조절 가능.
    """

    def __init__(self, detail: str = "auto", **kwargs: Any) -> None:
        self.detail = detail
        super().__init__(**kwargs)

    def _set_prompt(self) -> Runnable:
        return RunnableLambda(self._build_messages)

    def _build_messages(self, inputs: dict[str, Any]) -> list[Any]:
        img_paths: list[str] = inputs["img_paths"]
        text: str = inputs.get("text", "")

        content: list[dict[str, Any]] = [
            encode_image(p, detail=self.detail) for p in img_paths
        ]
        if text:
            content.append({"type": "text", "text": text})

        return [
            SystemMessage(content=self.template),
            HumanMessage(content=content),
        ]
