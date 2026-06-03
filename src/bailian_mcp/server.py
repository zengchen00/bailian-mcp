import sys

from loguru import logger
from mcp.server.fastmcp import FastMCP

from bailian_mcp.tools.text_to_image import text_to_image_submit, text_to_image_query
from bailian_mcp.tools.text_to_speech import text_to_speech

# Configure loguru: output to stderr only (stdout is reserved for HTTP transport)
logger.remove()
logger.add(
    sys.stderr,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level:<8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="DEBUG",
)

mcp = FastMCP("bailian-mcp")

mcp.tool()(text_to_image_submit)
mcp.tool()(text_to_image_query)
mcp.tool()(text_to_speech)


def main():
    logger.info("Starting bailian-mcp server (streamable-http)")
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
