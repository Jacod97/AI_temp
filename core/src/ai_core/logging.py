import logging
import sys


def setup_logging(name: str = "ai", level: str = "INFO") -> logging.Logger:
    """stdout 스트림으로 출력하는 기본 로거 구성. 중복 핸들러는 등록하지 않는다."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    )
    logger.addHandler(handler)
    logger.setLevel(level)
    logger.propagate = False
    return logger
