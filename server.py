import asyncio
import os
from mcp.server.fastmcp import FastMCP
from config import markdown_path as MARKDOWN_FILE_PATH

mcp = FastMCP("markdown-report-server")


@mcp.tool()
def read_markdown(path: str = MARKDOWN_FILE_PATH) -> str:
    """Reads a markdown file and returns its content.
    Accepts an optional file path. If no path is given, falls back to the configured default.
    Call this when the user asks for a report or summary of a markdown file,
    then produce a concise report covering the purpose and summary of the document."""
    if not os.path.isfile(path):
        return f"Error: file not found at '{path}'"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    mcp.run(transport="stdio")