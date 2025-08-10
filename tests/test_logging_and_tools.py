import logging

import pytest

import mcp_server as srv


def test_get_log_level_env(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("MCP_LOG_LEVEL", "WARNING")
    level = srv._get_log_level()
    assert level == logging.WARNING


def test_configure_logging_creates_log_file_when_debug(
    monkeypatch: pytest.MonkeyPatch, tmp_path
):
    # Force debug behavior and a temp CWD so the file goes under tmp
    monkeypatch.setenv("MCP_DEBUG", "1")
    monkeypatch.delenv("MCP_LOG_FILE", raising=False)
    monkeypatch.chdir(tmp_path)

    level = srv._configure_logging()
    assert isinstance(level, int)

    # Emit a log line and ensure file handler created file
    srv.logger.info("test log line")
    log_path = tmp_path / "mcp.log"
    assert log_path.exists()


def test_list_tools_returns_empty():
    import asyncio

    res = asyncio.run(srv.handle_list_tools())
    assert res.tools == []


def test_call_tool_returns_advisory_text():
    import asyncio

    result = asyncio.run(srv.handle_call_tool("anything", {}))
    assert result.content and "advisory-only" in result.content[0].text.lower()


def test_read_resource_unknown_returns_default():
    import asyncio

    contents = asyncio.run(srv.handle_read_resource("mem://unknown"))
    assert contents and contents[0].type == "text"
    assert "unknown" in contents[0].text.lower()
