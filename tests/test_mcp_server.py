import asyncio

import pytest

import mcp_server as srv


def test_module_metadata_present():
    assert isinstance(srv.server.name, str) and srv.server.name


def test_advisory_resource_list():
    # list_resources is async; run using asyncio.run for modern loop handling
    result = asyncio.run(srv.handle_list_resources())
    assert result.resources, "Expected at least one resource"
    res = result.resources[0]
    assert str(res.uri) == "mem://ci-advisory"
    assert res.mimeType == "text/markdown"


def test_get_prompt_known_and_unknown():
    # known prompt
    known = asyncio.run(srv.handle_get_prompt("ci-advisory"))
    assert known.messages and any(
        hasattr(m.content, "text") and "CI Advisory" in m.content.text
        for m in known.messages
    )

    # unknown prompt returns a default message
    unknown = asyncio.run(srv.handle_get_prompt("does-not-exist"))
    assert "Unknown prompt" in (unknown.description or "")


@pytest.mark.asyncio
async def test_read_resource_returns_markdown():
    contents = await srv.handle_read_resource("mem://ci-advisory")
    assert contents and contents[0].type == "text"
    assert "secret scanning" in contents[0].text
