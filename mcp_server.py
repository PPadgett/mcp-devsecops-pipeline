#!/usr/bin/env python3
"""
Minimal stdio MCP server for Cursor reproduction.

Exposes a single tool "echo" and lists tools. This branch intentionally keeps the
implementation tiny to isolate Cursor integration issues.
"""

from __future__ import annotations

from typing import Any, Dict, List

import anyio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolResult, ListToolsResult, TextContent, Tool


server = Server("minimal-cursor-repro")


@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    tools: List[Tool] = [
        Tool(
            name="echo",
            description="Echo text back to the client",
            inputSchema={
                "type": "object",
                "properties": {"text": {"type": "string"}},
                "required": ["text"],
            },
        )
    ]
    return ListToolsResult(tools=tools)


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    if name == "echo":
        text = str(arguments.get("text", ""))
        return CallToolResult(content=[TextContent(type="text", text=text)])
    return CallToolResult(content=[TextContent(type="text", text=f"unknown tool: {name}")])


async def main() -> None:
    async with stdio_server(server):
        await server.run()


if __name__ == "__main__":
    anyio.run(main)


