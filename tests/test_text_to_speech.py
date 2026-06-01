import pytest
from bailian_mcp.tools.text_to_speech import text_to_speech


@pytest.mark.skipif(not __import__("os").getenv("ANTHROPIC_API_KEY"), reason="No API key")
def test_text_to_speech_basic():
    result = text_to_speech(text="你好", voice="Cherry")
    assert result["voice"] == "Cherry"
    assert result["local_path"]
    assert __import__("pathlib").Path(result["local_path"]).exists()


def test_text_to_speech_invalid_text():
    with pytest.raises(Exception):
        text_to_speech(text="")
