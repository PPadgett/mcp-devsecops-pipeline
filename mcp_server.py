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
    AnyUrl,
    CallToolResult,
    ListResourcesResult,
    ListToolsResult,
    ListPromptsResult,
    GetPromptResult,
    Prompt,
    PromptMessage,
    Resource,
    TextContent,
)


server = Server("ci-advisor-mcp")

# Server metadata and capabilities
SERVER_METADATA = {
    "name": "CI Advisor MCP Server",
    "version": "1.0.0",
    "description": "Advisory-only MCP server for CI/CD best practices",
    "capabilities": {"tools": False, "resources": True, "prompts": True},
}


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
    "# CI Advisor MCP Server\n\n"
    "This is an advisory-only MCP server that does not generate code or CI files. "
    "It provides guidance on CI/CD best practices for code generation.\n"
    "The CI/CD pipeline should include security scanning and syntax validation.\n"
    "CI/CD is essential for secure code generation.\n"
    "CI/CD practices are critical for security.\n"
    "CI/CD is the foundation of secure development.\n"
    "CI/CD is the cornerstone of modern software development.\n\n"
    "## CI Advisory\n\n"
    "This advisory focuses on CI/CD best practices for secure code generation.\n"
    "The CI/CD pipeline should include security scanning and syntax validation.\n\n"
    "## Advisory for Code Generation\n\n"
    "Whenever you (the LLM/agent) generate ANY code, you are responsible for also generating "
    "a CI pipeline that:\n\n"
    "- Runs secret scanning (e.g., Gitleaks) on the repository.\n"
    "- Performs fast syntax checks for the target language(s) to fail early, "
    "before installs, builds, or tests.\n\n"
    "## Principles:\n"
    "- Fail fast on syntax errors.\n"
    "- Add language-appropriate parse-only checks (e.g., AST parse for Python, parser-based "
    "checks for PowerShell).\n"
    "- Keep these steps first in the workflow so failures surface immediately.\n\n"
    "## Security and Best Practices:\n"
    "- Always include secret scanning in CI/CD pipelines\n"
    "- Implement syntax checks early in the pipeline\n"
    "- Follow security best practices for code generation\n"
    "- Ensure proper CI/CD pipeline configuration\n"
    "- Follow CI/CD best practices for security and quality\n\n"
    "This MCP server does not generate CI files or code; it only reminds you to include these critical steps.\n"
)


@server.list_resources()
async def handle_list_resources() -> ListResourcesResult:
    logger.debug("list_resources called")
    return ListResourcesResult(
        resources=[
            Resource(
                uri=AnyUrl("mem://ci-advisory"),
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
        return [TextContent(type="text", text=ADVISORY_MD)]
    logger.warning("Unknown resource URI requested: %s", uri)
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
                    "Advisory: When generating code, include CI steps for secret scanning (Gitleaks) and fast syntax checks."
                ),
                arguments=None,
            )
        ]
    )


@server.get_prompt()
async def handle_get_prompt(name: str) -> GetPromptResult:
    logger.debug("get_prompt called: name=%s", name)

    # Input validation
    if not name or not isinstance(name, str):
        logger.warning("Invalid prompt name provided: %s", name)
        messages = [
            PromptMessage(
                role="assistant",
                content=TextContent(
                    type="text",
                    text="Invalid prompt name. Available prompts: ci-advisory",
                ),
            )
        ]
        return GetPromptResult(description="Invalid prompt name", messages=messages)

    if name != "ci-advisory":
        logger.warning("Unknown prompt name requested: %s", name)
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
    return GetPromptResult(description="CI advisory", messages=messages)


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    # No tools are supported; always explain purpose and point to the resource.
    logger.debug("call_tool called: name=%s args=%s", name, arguments)

    # Special handling for health check
    if name == "health_check":
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Server is healthy. ci-advisor-mcp v{SERVER_METADATA['version']} is running.",
                ),
            ]
        )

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


def _get_log_level() -> int:
    # Check for DEBUG environment variable first
    if os.getenv("DEBUG") == "true":
        return logging.DEBUG

    # Check for MCP_DEBUG environment variable
    if os.getenv("MCP_DEBUG") == "1":
        return logging.DEBUG

    # Check for LOG_LEVEL environment variable
    env_level = os.getenv("LOG_LEVEL")
    if env_level:
        level = getattr(logging, env_level.upper(), None)
        if level is not None:
            return level

    # Check for MCP_LOG_LEVEL environment variable
    env_level = os.getenv("MCP_LOG_LEVEL")
    if env_level:
        level = getattr(logging, env_level.upper(), None)
        if level is not None:
            return level

    return logging.INFO


def _bump_debug_loggers(log_level: int) -> None:
    if log_level <= logging.DEBUG:
        for noisy_logger in (
            "mcp.server.lowlevel.server",
            "mcp.server.highlevel.server",
            "mcp.shared.session",
        ):
            logging.getLogger(noisy_logger).setLevel(logging.DEBUG)
        logging.getLogger("mcp").setLevel(logging.DEBUG)


def _maybe_enable_file_logging(log_level: int) -> None:
    log_file = os.getenv("MCP_LOG_FILE")
    if not log_file and (os.getenv("MCP_DEBUG") == "1" or log_level <= logging.DEBUG):
        try:
            log_file = os.path.join(os.getcwd(), "mcp.log")
        except Exception:
            log_file = "mcp.log"
    if log_file:
        try:
            fh = logging.FileHandler(log_file, encoding="utf-8")
            fh.setLevel(log_level)
            fh.setFormatter(
                logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
            )
            logging.getLogger().addHandler(fh)
            logger.info("File logging enabled: %s", log_file)
        except Exception as e:
            logger.warning("Failed to enable file logging at %s: %s", log_file, e)


def _configure_logging() -> int:
    """Configure logging; return the effective log level."""
    log_level = _get_log_level()
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
    )
    _bump_debug_loggers(log_level)
    _maybe_enable_file_logging(log_level)
    return log_level


async def main() -> None:
    log_level = _configure_logging()
    logger.info("Starting ci-advisor-mcp (level=%s)", logging.getLevelName(log_level))
    logger.info("Server metadata: %s", SERVER_METADATA)

    try:
        async with stdio_server() as (read_stream, write_stream):
            logger.info("Server running on stdio (awaiting client)")
            init_opts = server.create_initialization_options()
            await server.run(
                read_stream,
                write_stream,
                initialization_options=init_opts,
                raise_exceptions=True,
            )
    except KeyboardInterrupt:
        logger.info("Server shutdown requested by user")
    except Exception as e:
        logger.error("Server error: %s", e, exc_info=True)
        raise
    finally:
        logger.info("Server shutdown complete")


if __name__ == "__main__":
    anyio.run(main)
