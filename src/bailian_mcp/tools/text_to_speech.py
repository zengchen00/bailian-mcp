import base64
import requests
from http import HTTPStatus
from urllib.parse import urlparse, unquote
from pathlib import PurePosixPath
import dashscope
from loguru import logger

from bailian_mcp.config import get_api_key, OUTPUT_DIR, BASE_URL


def text_to_speech(
    text: str,
    voice: str = "Cherry",
    model: str = "qwen3-tts-flash",
    language_type: str = "Auto",
) -> dict:
    """将文本合成为语音音频。

    Args:
        text: 要合成的文本，千问-TTS模型最大512 Token，其他模型最大600字符
        voice: 音色名称，默认 Cherry
        model: 模型名称，可选 qwen3-tts-flash, qwen-tts, cosyvoice-v1
        language_type: 语种，可选: Auto, Chinese, English, Japanese, Korean,
                       French, German, Italian, Portuguese, Spanish, Russian

    Returns:
        包含生成音频信息的字典
    """
    logger.info("text_to_speech called | text={!r}, voice={}, model={}, language_type={}", text, voice, model, language_type)

    dashscope.base_http_api_url = BASE_URL

    try:
        response = dashscope.MultiModalConversation.call(
            model=model,
            api_key=get_api_key(),
            text=text,
            voice=voice,
            language_type=language_type,
        )
    except Exception as e:
        logger.error("Error executing tool text_to_speech: {}", e)
        raise

    if response.status_code != HTTPStatus.OK:
        logger.error("text_to_speech failed | code={}, message={}", response.code, response.message)
        raise RuntimeError(f"TTS failed: code={response.code}, message={response.message}")

    audio = response.output.audio
    url = audio.get("url") or ""
    audio_id = audio.get("id", "")
    expires_at = audio.get("expires_at", 0)

    if url:
        # Download audio
        audio_data = requests.get(url).content
        file_name = PurePosixPath(unquote(urlparse(url).path)).parts[-1]
    else:
        # Base64 encoded data
        data = audio.get("data")
        if not data:
            logger.error("text_to_speech failed | no audio data in response")
            raise RuntimeError("No audio data in response")
        audio_data = base64.b64decode(data)
        file_name = f"{audio_id or 'tts'}.wav"

    local_path = OUTPUT_DIR / file_name
    local_path.write_bytes(audio_data)

    usage = response.usage
    characters = usage.get("characters", 0) if usage else 0

    result_data = {
        "audio_id": audio_id,
        "model": model,
        "voice": voice,
        "url": url,
        "local_path": str(local_path),
        "expires_at": expires_at,
        "characters": characters,
    }
    logger.info("text_to_speech done | audio_id={}, model={}, local_path={}", audio_id, model, local_path)
    return result_data
