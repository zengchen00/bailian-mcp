import pytest
from bailian_mcp.tools.text_to_image import text_to_image


@pytest.mark.skipif(not __import__("os").getenv("ANTHROPIC_API_KEY"), reason="No API key")
def test_text_to_image_basic():
    result = text_to_image(prompt="一只猫", n=1, size="1024*1024")
    assert result["image_count"] == 1
    assert len(result["images"]) == 1
    assert result["images"][0]["url"].startswith("https://")
    assert __import__("pathlib").Path(result["images"][0]["local_path"]).exists()


def test_text_to_image_invalid_prompt():
    with pytest.raises(Exception):
        text_to_image(prompt="", n=1)
