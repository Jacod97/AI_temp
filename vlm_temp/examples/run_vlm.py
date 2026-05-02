from langchain_openai import ChatOpenAI

from ai_core import Settings
from vlm_temp import VLMTemplate


def main() -> None:
    settings = Settings()
    vlm = VLMTemplate(
        llm=ChatOpenAI(
            model=settings.model_name,  # vision 가능 모델로 설정 권장 (gpt-4o-mini 등)
            temperature=settings.temperature,
            api_key=settings.openai_api_key,
        ),
        template="당신은 이미지를 정확히 묘사하는 한국어 어시스턴트입니다.",
        detail="auto",
        settings=settings,
    )

    # 단일 이미지 (길이 1짜리 리스트):
    print("== single image ==")
    print(
        vlm.invoke(
            {
                "img_paths": ["sample.jpg"],
                "text": "이 이미지를 한 줄로 묘사해줘.",
            }
        )
    )

    # 멀티 이미지:
    print("\n== multi image ==")
    print(
        vlm.invoke(
            {
                "img_paths": ["a.jpg", "b.jpg"],
                "text": "두 이미지의 차이점을 한국어로 설명해줘.",
            }
        )
    )

    print("\n== usage ==")
    print(vlm.usage())


if __name__ == "__main__":
    main()
