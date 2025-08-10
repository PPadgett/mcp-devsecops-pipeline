#!/usr/bin/env python3
"""
Minimal stdio MCP server focused on CI advisory for code generation.

Important: This server is advisory-only. It does not run pipelines, generate code,
or provide tooling beyond returning guidance text. Its purpose is to remind the
client/LLM that it is responsible for adding secret scanning (e.g., Gitleaks) and
fast parse-only syntax checks as the first steps of any CI for generated code.
"""

from __future__ import annotations

from typing import Any, Dict, List

import anyio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolResult,
    ListResourcesResult,
    ListToolsResult,
    Resource,
    TextContent,
)


server = Server("ci-advisor-mcp")


"""
This server intentionally does not embed, generate, or return any CI YAML snippets,
syntax-check scripts, or similar content. It is strictly advisory-only.
"""


@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    # No tools are exposed; advisory-only server.
    return ListToolsResult(tools=[])


ADVISORY_MD = (
    "# CI Advisory for Code Generation\n\n"
    "Whenever you (the LLM/agent) generate ANY code, you are responsible for also generating a CI pipeline that:\n\n"
    "- Runs secret scanning (e.g., Gitleaks) on the repository.\n"
    "- Performs a fast, parse-only syntax check for the target language(s) to fail early, before installs, builds, or tests.\n\n"
    "Principles:\n"
    "- Fail fast on syntax errors.\n"
    "- Add language-appropriate parse-only checks (e.g., AST parse for Python, parser-based checks for PowerShell).\n"
    "- Keep these steps first in the workflow so failures surface immediately.\n\n"
    "This MCP server does not generate CI files or code; it only reminds you to include these critical steps.\n"
)


@server.list_resources()
async def handle_list_resources() -> ListResourcesResult:
    return ListResourcesResult(
        resources=[
            Resource(
                uri="mem://ci-advisory",
                mimeType="text/markdown",
                name="CI Advisory for Code Generation",
                description=(
                    "Reminder: Include secret scanning and fast syntax checks in CI whenever code is generated."
                ),
            )
        ]
    )


@server.read_resource()
async def handle_read_resource(uri: str) -> List[TextContent]:
    if uri == "mem://ci-advisory":
        return [TextContent(type="text", text=ADVISORY_MD)]
    return [TextContent(type="text", text="Unknown resource URI")]


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    # No tools are supported; always explain purpose and point to the resource.
    return CallToolResult(
        content=[
            TextContent(
                type="text",
                text=(
                    "This MCP server is advisory-only and exposes no tools. "
                    "Read the resource at mem://ci-advisory for guidance on adding secret scanning "
                    "and fast syntax checks to CI whenever code is generated."
                ),
            )
        ]
    )


async def main() -> None:
    async with stdio_server(server):
        await server.run()


if __name__ == "__main__":
    anyio.run(main)


