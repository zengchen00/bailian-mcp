import os
from pathlib import Path

# API key: use ANTHROPIC_API_KEY as requested
API_KEY = os.getenv("ANTHROPIC_API_KEY")
if not API_KEY:
    raise RuntimeError("ANTHROPIC_API_KEY environment variable not set")

# Base URL for DashScope (Beijing region)
BASE_URL = os.getenv("DASHSCOPE_BASE_URL", "https://dashscope.aliyuncs.com/api/v1")

# Output directory for generated images and audio
OUTPUT_DIR = Path(os.getenv("BAILIAN_OUTPUT_DIR", Path(__file__).parent.parent.parent / "output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
