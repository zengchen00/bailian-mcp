import logging
import sys

from mcp.server.fastmcp import FastMCP

from bailian_mcp.tools.text_to_image import text_to_image
from bailian_mcp.tools.text_to_speech import text_to_speech

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    stream=sys.stderr,
)

mcp = FastMCP("bailian-mcp")

mcp.tool()(text_to_image)
mcp.tool()(text_to_speech)


def main():
    mcp.run()


if __name__ == "__main__":
    main()
