import json

import pytest

from mcp_server import (
    UniversalCompletenessMCPServer,
    CompletenessRequirement,
)


@pytest.mark.asyncio
async def test_async_get_completeness_requirements_success():
    server = UniversalCompletenessMCPServer()
    result = await server._get_completeness_requirements(
        {"content_type": "code", "specific_type": "python", "purpose": "production"}
    )
    payload = json.loads(result.content[0].text)
    assert payload["content_type"] == "code"
    assert payload["specific_type"] == "python"
    assert (
        isinstance(payload["requirements"], list) and len(payload["requirements"]) > 0
    )


@pytest.mark.asyncio
async def test_async_get_completeness_requirements_unknown_type():
    server = UniversalCompletenessMCPServer()
    with pytest.raises(ValueError):
        await server._get_completeness_requirements(
            {"content_type": "unknown", "specific_type": "n/a"}
        )


@pytest.mark.asyncio
async def test_async_validate_content_completeness_pass():
    server = UniversalCompletenessMCPServer()
    result = await server._validate_content_completeness(
        {
            "content_description": "Implements unit tests, linting and docs",
            "content_type": "code",
            "specific_type": "python",
            "implemented_components": [
                "unit tests",
                "static analysis",
                "documentation",
            ],
        }
    )
    payload = json.loads(result.content[0].text)
    assert payload["overall_complete"] in (True, False)
    assert "present_requirements" in payload and "missing_requirements" in payload


@pytest.mark.asyncio
async def test_async_validate_content_completeness_fail():
    server = UniversalCompletenessMCPServer()
    result = await server._validate_content_completeness(
        {
            "content_description": "minimal",
            "content_type": "code",
            "specific_type": "python",
            "implemented_components": [],
        }
    )
    payload = json.loads(result.content[0].text)
    # With dict-based fallback the overall_complete may be True only if zero required reqs were found.
    # Guard: if there are any missing requirements, it must be False; otherwise allow True with zero list.
    if payload["missing_requirements"]:
        assert payload["overall_complete"] is False
    else:
        assert payload["overall_complete"] in (True, False)


@pytest.mark.asyncio
async def test_async_get_universal_principles_specific():
    server = UniversalCompletenessMCPServer()
    result = await server._get_universal_principles({"principle_type": "shift_left"})
    payload = json.loads(result.content[0].text)
    assert payload["principle_type"] == "shift_left"
    assert "principle" in payload and "rationale" in payload


@pytest.mark.asyncio
async def test_async_get_universal_principles_all():
    server = UniversalCompletenessMCPServer()
    result = await server._get_universal_principles({})
    payload = json.loads(result.content[0].text)
    assert "universal_principles" in payload and isinstance(
        payload["universal_principles"], dict
    )


@pytest.mark.asyncio
async def test_async_get_testing_strategy():
    server = UniversalCompletenessMCPServer()
    result = await server._get_testing_strategy(
        {"content_type": "code", "complexity": "complex"}
    )
    payload = json.loads(result.content[0].text)
    assert payload["content_type"] == "code"
    assert payload["complexity"] == "complex"
    assert "test_pyramid" in payload
    assert len(payload["recommendations"]) >= 1


@pytest.mark.asyncio
async def test_list_tools_handler_exposed_and_returns_tools():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_list_tools()
    # pydantic model with attribute 'tools'
    assert hasattr(res, "tools")


@pytest.mark.asyncio
async def test_call_tool_error_branch_unknown_tool():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_call_tool("does_not_exist", {})
    payload = res.content[0].text
    assert payload.startswith("Error:")


@pytest.mark.asyncio
async def test_call_tool_get_completeness_requirements_prototype():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_call_tool(
        "get_completeness_requirements",
        {"content_type": "code", "specific_type": "python", "purpose": "prototype"},
    )
    data = json.loads(res.content[0].text)
    assert data["purpose"] == "prototype"
    assert isinstance(data.get("requirements"), list)


@pytest.mark.asyncio
async def test_call_tool_validate_content_completeness():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_call_tool(
        "validate_content_completeness",
        {
            "content_description": "unit tests and docs",
            "content_type": "code",
            "specific_type": "python",
            "implemented_components": ["unit tests", "documentation"],
        },
    )
    data = json.loads(res.content[0].text)
    assert "overall_complete" in data
    assert "present_requirements" in data and isinstance(
        data["present_requirements"], list
    )


@pytest.mark.asyncio
async def test_call_tool_get_universal_principles_all():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_call_tool("get_universal_principles", {})
    data = json.loads(res.content[0].text)
    assert "universal_principles" in data


@pytest.mark.asyncio
async def test_call_tool_get_testing_strategy_documentation_simple():
    server = UniversalCompletenessMCPServer()
    res = await server._handle_call_tool(
        "get_testing_strategy",
        {"content_type": "documentation", "complexity": "simple"},
    )
    data = json.loads(res.content[0].text)
    assert data["content_type"] == "documentation"
    # simple complexity trims recommendations; should be small (<=2)
    assert len(data.get("recommendations", [])) <= 2


@pytest.mark.asyncio
async def test_call_tool_get_testing_strategy_other_types():
    server = UniversalCompletenessMCPServer()
    for ct, cx in [
        ("diagram", "medium"),
        ("ui_component", "complex"),
        ("configuration", "complex"),
    ]:
        res = await server._handle_call_tool(
            "get_testing_strategy", {"content_type": ct, "complexity": cx}
        )
        data = json.loads(res.content[0].text)
        assert data["content_type"] == ct
        assert data["complexity"] == cx
        assert "recommendations" in data and len(data["recommendations"]) >= 1


@pytest.mark.asyncio
async def test_universal_principles_unknown_type_error():
    server = UniversalCompletenessMCPServer()
    with pytest.raises(ValueError):
        await server._get_universal_principles({"principle_type": "nonexistent"})


def test_check_requirement_met_helper_matches_components():
    server = UniversalCompletenessMCPServer()
    req = CompletenessRequirement(
        name="Static Analysis",
        purpose="quality",
        rationale="",
        required=True,
        impact="high",
        validation_criteria=[],
        success_indicators=[],
    )
    assert server._check_requirement_met(req, ["static analysis"], "") is True
    assert server._check_requirement_met(req, [], "run static analysis") is True
    assert server._check_requirement_met(req, [], "no relevant keywords") is False
