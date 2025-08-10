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
import logging
import os
import sys

import anyio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolResult,
    ListResourcesResult,
    ListToolsResult,
    ListPromptsResult,
    GetPromptResult,
    Prompt,
    PromptMessage,
    ListRootsResult,
    Root,
    Resource,
    TextContent,
)


server = Server("ci-advisor-mcp")


"""
This server intentionally does not embed, generate, or return any CI YAML snippets,
syntax-check scripts, or similar content. It is strictly advisory-only.
"""


logger = logging.getLogger("ci-advisor-mcp")


@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    # No tools are exposed; advisory-only server.
    logger.debug("list_tools called")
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
    logger.debug("list_resources called")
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
    logger.debug("read_resource called: uri=%s", uri)
    if uri == "mem://ci-advisory":
        logger.debug("read_resource returning advisory markdown")
        return [TextContent(type="text", text=ADVISORY_MD)]
    return [TextContent(type="text", text="Unknown resource URI")]


# Minimal prompt surface so Cursor recognizes the server
@server.list_prompts()
async def handle_list_prompts() -> ListPromptsResult:
    logger.debug("list_prompts called")
    return ListPromptsResult(
        prompts=[
            Prompt(
                name="ci-advisory",
                description=(
                    "Advisory: When generating code, include CI steps for Gitleaks and fast syntax checks."
                ),
                arguments=None,
                meta=None,
            )
        ]
    )


@server.get_prompt()
async def handle_get_prompt(name: str) -> GetPromptResult:
    logger.debug("get_prompt called: name=%s", name)
    if name != "ci-advisory":
        # Return a default message for unknown prompt names
        messages = [
            PromptMessage(
                role="assistant",
                content=TextContent(
                    type="text",
                    text=(
                        "This server exposes a single prompt 'ci-advisory'. "
                        "It reminds you to add Gitleaks secret scanning and fast syntax checks to CI."
                    ),
                ),
            )
        ]
        return GetPromptResult(description="Unknown prompt", messages=messages)

    messages = [
        PromptMessage(
            role="assistant",
            content=TextContent(type="text", text=ADVISORY_MD),
        )
    ]
    logger.debug("get_prompt returning advisory markdown message")
    return GetPromptResult(description="CI advisory", messages=messages)


# Optional roots so Cursor can request workspace roots without error
@server.list_roots()
async def handle_list_roots() -> ListRootsResult:
    logger.debug("list_roots called")
    # Provide a single read-only root pointing to current working directory
    try:
        cwd = os.getcwd()
    except Exception:
        cwd = "."
    return ListRootsResult(roots=[Root(uri=f"file://{cwd}")])


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    # No tools are supported; always explain purpose and point to the resource.
    logger.debug("call_tool called: name=%s args=%s", name, arguments)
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
    # Configure logging to stderr; enable DEBUG with MCP_DEBUG=1 or set MCP_LOG_LEVEL
    env_level = os.getenv("MCP_LOG_LEVEL", "DEBUG" if os.getenv("MCP_DEBUG") == "1" else "INFO")
    try:
        log_level = getattr(logging, env_level.upper(), logging.INFO)
    except Exception:
        log_level = logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
    )
    # Increase verbosity of mcp internals when debug logging is enabled
    if log_level <= logging.DEBUG:
        for noisy_logger in (
            "mcp.server.lowlevel.server",
            "mcp.server.highlevel.server",
            "mcp.shared.session",
        ):
            logging.getLogger(noisy_logger).setLevel(logging.DEBUG)

    # Optional file logging when MCP_LOG_FILE is set
    log_file = os.getenv("MCP_LOG_FILE")
    if log_file:
        try:
            fh = logging.FileHandler(log_file, encoding="utf-8")
            fh.setLevel(log_level)
            fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
            logging.getLogger().addHandler(fh)
            logger.info("File logging enabled: %s", log_file)
        except Exception as e:
            logger.warning("Failed to enable file logging at %s: %s", log_file, e)

    logger.info("Starting ci-advisor-mcp (level=%s)", logging.getLevelName(log_level))

    # stdio_server yields (read_stream, write_stream)
    async with stdio_server() as (read_stream, write_stream):
        logger.info("Server running on stdio (awaiting client)")
        # Provide a proper InitializationOptions object for this mcp package version
        # Also request server-side logging to be visible to the client
        init_opts = server.create_initialization_options(
            notification_options=None,
            experimental_capabilities={
                "logging": {"level": os.getenv("MCP_LOG_LEVEL", "DEBUG").upper()}
            },
        )
        try:
            server.set_logging_level()
        except Exception as e:
            logger.debug("set_logging_level not supported: %s", e)
        await server.run(
            read_stream,
            write_stream,
            initialization_options=init_opts,
            raise_exceptions=True,
        )


if __name__ == "__main__":
    anyio.run(main)


