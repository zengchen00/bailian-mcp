# Bailian MCP

MCP server that exposes Alibaba Cloud Bailian (DashScope) capabilities:
- **text_to_image** — Text-to-image generation via wanx models
- **text_to_speech** — Text-to-speech synthesis via Qwen-TTS / CosyVoice

## Setup

```bash
# Create virtual environment and install dependencies
uv sync

# Set your API key
cp .env.example .env
# Edit .env with your actual API key
```

## Run

```bash
uv run python -m bailian_mcp.server
```

## Project Structure

```
src/bailian_mcp/
├── __init__.py
├── config.py          # Configuration (API key, output dir)
├── server.py          # MCP server entry point
└── tools/
    ├── text_to_image.py
    └── text_to_speech.py
```
