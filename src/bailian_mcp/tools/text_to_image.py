import os
import requests
from http import HTTPStatus
from urllib.parse import urlparse, unquote
from pathlib import PurePosixPath
from dashscope import ImageSynthesis

from bailian_mcp.config import API_KEY, OUTPUT_DIR


def text_to_image(
    prompt: str,
    style: str = "<auto>",
    size: str = "1024*1024",
    n: int = 1,
    model: str = "wanx-v1",
) -> dict:
    """根据文本描述生成图像。

    Args:
        prompt: 正向提示词，描述期望的图像内容和视觉特点，不超过800字符
        style: 图像风格，可选: <auto>, <photography>, <portrait>, <3d cartoon>,
               <anime>, <oil painting>, <watercolor>, <sketch>, <chinese painting>,
               <flat illustration>
        size: 输出图像分辨率，可选: 1024*1024, 720*1280, 768*1152, 1280*720
        n: 生成图片数量，1-4
        model: 模型名称，默认 wanx-v1

    Returns:
        包含生成图片信息的字典
    """
    rsp = ImageSynthesis.call(
        api_key=API_KEY,
        model=model,
        prompt=prompt,
        n=n,
        style=style,
        size=size,
    )

    if rsp.status_code != HTTPStatus.OK:
        raise RuntimeError(f"Image synthesis failed: code={rsp.code}, message={rsp.message}")

    results = []
    for i, result in enumerate(rsp.output.results, 1):
        url = result.url
        # Download and save locally
        img_data = requests.get(url).content
        file_name = PurePosixPath(unquote(urlparse(url).path)).parts[-1]
        local_path = OUTPUT_DIR / file_name
        local_path.write_bytes(img_data)
        results.append({
            "index": i,
            "url": url,
            "local_path": str(local_path),
        })

    return {
        "task_id": rsp.output.task_id,
        "model": model,
        "image_count": len(results),
        "images": results,
    }
