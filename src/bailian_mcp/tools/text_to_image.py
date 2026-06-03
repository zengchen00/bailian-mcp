import requests
from http import HTTPStatus
from urllib.parse import urlparse, unquote
from pathlib import PurePosixPath
from dashscope import ImageSynthesis
from loguru import logger

from bailian_mcp.config import get_api_key, OUTPUT_DIR


def text_to_image_submit(
    prompt: str,
    style: str = "<auto>",
    size: str = "1024*1024",
    n: int = 1,
    model: str = "wanx-v1",
) -> dict:
    """提交异步图片生成任务，立即返回 task_id。

    Args:
        prompt: 正向提示词，描述期望的图像内容和视觉特点，不超过800字符
        style: 图像风格，可选: <auto>, <photography>, <portrait>, <3d cartoon>,
               <anime>, <oil painting>, <watercolor>, <sketch>, <chinese painting>,
               <flat illustration>
        size: 输出图像分辨率，可选: 1024*1024, 720*1280, 768*1152, 1280*720
        n: 生成图片数量，1-4
        model: 模型名称，默认 wanx-v1

    Returns:
        包含 task_id 的字典
    """
    logger.info("text_to_image_submit called | prompt={!r}, style={}, size={}, n={}, model={}", prompt, style, size, n, model)

    # Ensure style has angle brackets (DashScope API requirement)
    if not style.startswith("<"):
        style = f"<{style}>"

    try:
        rsp = ImageSynthesis.call(
            api_key=get_api_key(),
            model=model,
            prompt=prompt,
            n=n,
            style=style,
            size=size,
        )
    except Exception as e:
        logger.error("Error executing tool text_to_image_submit: {}", e)
        raise

    if rsp.status_code != HTTPStatus.OK:
        logger.error("text_to_image_submit failed | code={}, message={}", rsp.code, rsp.message)
        raise RuntimeError(f"Image synthesis submit failed: code={rsp.code}, message={rsp.message}")

    task_id = rsp.output.task_id
    result_data = {"task_id": task_id, "model": model}
    logger.info("text_to_image_submit done | task_id={}", task_id)
    return result_data


def text_to_image_query(task_id: str, model: str = "wanx-v1") -> dict:
    """查询图片生成任务状态。如果任务完成，自动下载图片到本地。

    Args:
        task_id: 由 text_to_image_submit 返回的任务 ID
        model: 模型名称，默认 wanx-v1

    Returns:
        包含任务状态和图片信息的字典。任务成功时包含图片 URL 和 local_path。
    """
    logger.info("text_to_image_query called | task_id={}", task_id)

    try:
        rsp = ImageSynthesis.fetch(task=task_id, api_key=get_api_key())
    except Exception as e:
        logger.error("Error executing tool text_to_image_query: {}", e)
        raise

    if rsp.status_code != HTTPStatus.OK:
        logger.error("text_to_image_query failed | code={}, message={}", rsp.code, rsp.message)
        raise RuntimeError(f"Image synthesis query failed: code={rsp.code}, message={rsp.message}")

    task_status = rsp.output.task_status if rsp.output else "UNKNOWN"
    logger.info("text_to_image_query result | task_id={}, status={}", task_id, task_status)

    if task_status == "SUCCEEDED":
        results = []
        for i, result in enumerate(rsp.output.results, 1):
            url = result.url
            img_data = requests.get(url).content
            file_name = PurePosixPath(unquote(urlparse(url).path)).parts[-1]
            local_path = OUTPUT_DIR / file_name
            local_path.write_bytes(img_data)
            results.append({
                "index": i,
                "url": url,
                "local_path": str(local_path),
            })

        result_data = {
            "task_id": task_id,
            "model": model,
            "status": task_status,
            "image_count": len(results),
            "images": results,
        }
        logger.info("text_to_image_query succeeded | image_count={}", len(results))
        return result_data

    # Still pending or running
    # Include error details if available for debugging
    error_msg = None
    if rsp.output:
        error_msg = rsp.output.get("message") or rsp.output.get("error_message")
    if error_msg:
        logger.warning("text_to_image_query | task_id={} status={} error={}", task_id, task_status, error_msg)

    return {
        "task_id": task_id,
        "model": model,
        "status": task_status,
        "image_count": 0,
        "images": [],
        "error": error_msg,
    }
