from pathlib import Path


def load_prompt(path: str | Path) -> str:
    """프롬프트 텍스트 파일을 UTF-8로 읽어 그대로 반환."""
    return Path(path).read_text(encoding="utf-8")
