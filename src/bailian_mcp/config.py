import os
from pathlib import Path

from loguru import logger

# Base URL for DashScope (Beijing region)
BASE_URL = os.getenv("DASHSCOPE_BASE_URL", "https://dashscope.aliyuncs.com/api/v1")

# Output directory for generated images and audio
OUTPUT_DIR = Path(os.getenv("BAILIAN_OUTPUT_DIR", Path(__file__).parent.parent.parent / "output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def get_api_key() -> str:
    """Read API key from system env var at call time rather than import time."""
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        logger.error("ANTHROPIC_API_KEY environment variable not set")
        raise RuntimeError("ANTHROPIC_API_KEY environment variable not set")
    return key
