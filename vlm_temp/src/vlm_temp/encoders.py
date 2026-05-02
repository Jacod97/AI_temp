import base64
import os
from io import BytesIO
from typing import Any

from PIL import Image

# Pillow 포맷명 매핑 — 키는 소문자 확장자, 값은 PIL save() 포맷.
_FORMAT_MAP: dict[str, str] = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".gif": "GIF",
    ".webp": "WEBP",
}

# PIL 포맷 → MIME 서브타입. 표준 MIME은 image/jpeg (image/jpg 아님).
_MIME_MAP: dict[str, str] = {
    "JPEG": "jpeg",
    "PNG": "png",
    "GIF": "gif",
    "WEBP": "webp",
}


def encode_image(img_path: str, detail: str = "auto") -> dict[str, Any]:
    """이미지 파일을 OpenAI vision 메시지 컴포넌트(`image_url` 타입)로 인코딩.

    detail은 "low" | "high" | "auto" — 토큰 사용량을 좌우한다.
    """
    ext = os.path.splitext(img_path)[1].lower()
    fmt = _FORMAT_MAP.get(ext, "PNG")
    mime = _MIME_MAP[fmt]

    with Image.open(img_path) as image:
        buffer = BytesIO()
        image.save(buffer, format=fmt)
        b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return {
        "type": "image_url",
        "image_url": {
            "url": f"data:image/{mime};base64,{b64}",
            "detail": detail,
        },
    }
