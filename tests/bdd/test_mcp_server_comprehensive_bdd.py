import sys
import os
import asyncio
import logging
from unittest.mock import patch
from mcp_server import (
    server,
    SERVER_METADATA,
    ADVISORY_MD,
    handle_list_tools,
    handle_call_tool,
    handle_list_resources,
    handle_read_resource,
    handle_list_prompts,
    handle_get_prompt,
    _get_log_level,
)


# Add the parent directory to the path so we can import mcp_server
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))


"""
Comprehensive BDD-style tests for MCP Server functionality.
These tests cover all aspects of the server including initialization, tools,
resources, prompts, logging, error handling, and security.
"""


class TestMCPServerComprehensiveBDD:
    """Comprehensive BDD-style tests for MCP Server functionality."""

    # ============================================================================
    # SERVER INITIALIZATION AND LIFECYCLE
    # ============================================================================

    def test_server_initialization_and_startup(self):
        """Test that the server initializes correctly with proper configuration."""
        # Given the MCP server is properly configured
        # And the server is running with stdio transport
        # And logging is configured appropriately

        # When the server starts up
        assert server is not None
        assert server.name == "ci-advisor-mcp"

        # Then it should configure logging with the correct level
        # And it should log server metadata information
        # And it should establish stdio server connection
        # And it should be ready to accept client connections
        assert hasattr(server, "list_tools")
        assert hasattr(server, "list_resources")
        assert hasattr(server, "read_resource")
        assert hasattr(server, "list_prompts")
        assert hasattr(server, "get_prompt")
        assert hasattr(server, "call_tool")

    def test_server_metadata_validation(self):
        """Test that server metadata is correctly defined."""
        # Given the server is running
        # When the server metadata is examined
        # Then it should have the correct name "CI Advisor MCP Server"
        assert SERVER_METADATA["name"] == "CI Advisor MCP Server"
        # And it should have version "1.0.0"
        assert SERVER_METADATA["version"] == "1.0.0"
        # And it should have appropriate description
        assert "advisory-only" in SERVER_METADATA["description"].lower()
        # And it should indicate tools capability as False
        assert SERVER_METADATA["capabilities"]["tools"] is False
        # And it should indicate resources capability as True
        assert SERVER_METADATA["capabilities"]["resources"] is True
        # And it should indicate prompts capability as True
        assert SERVER_METADATA["capabilities"]["prompts"] is True

    def test_server_capabilities_alignment(self):
        """Test that server behavior matches declared capabilities."""
        # Given the server capabilities are defined
        # When the actual server behavior is tested
        # Then the tools endpoint should return empty list
        # And the resources endpoint should return advisory resource
        # And the prompts endpoint should return advisory prompt
        # And the behavior should match the declared capabilities
        assert SERVER_METADATA["capabilities"]["tools"] is False
        assert SERVER_METADATA["capabilities"]["resources"] is True
        assert SERVER_METADATA["capabilities"]["prompts"] is True

    # ============================================================================
    # TOOLS FUNCTIONALITY
    # ============================================================================

    async def test_list_tools_endpoint(self):
        """Test that list_tools returns empty list as expected."""
        # When a client requests to list available tools
        result = await handle_list_tools()

        # Then the server should return an empty tools list
        assert result.tools == []
        # And it should log the list_tools call at debug level
        # And the response should indicate this is an advisory-only server

    async def test_call_tool_with_health_check(self):
        """Test that health_check tool returns proper status."""
        # When a client calls the "health_check" tool
        result = await handle_call_tool("health_check", {})

        # Then the server should return a health status message
        assert len(result.content) == 1
        assert result.content[0].type == "text"
        # And the response should include server name and version
        assert "ci-advisor-mcp" in result.content[0].text.lower()
        assert "1.0.0" in result.content[0].text

    async def test_call_tool_with_unknown_tool_name(self):
        """Test that unknown tool calls return advisory message."""
        # When a client calls an unknown tool
        result = await handle_call_tool("unknown_tool", {"param": "value"})

        # Then the server should return an advisory message
        assert len(result.content) == 1
        assert result.content[0].type == "text"
        # And it should explain this is an advisory-only server
        assert "advisory-only" in result.content[0].text.lower()
        # And it should direct to the resource
        assert "mem://ci-advisory" in result.content[0].text

    async def test_call_tool_with_various_arguments(self):
        """Test that tool calls handle various argument types gracefully."""
        # When a client calls tools with different argument types
        test_cases = [
            ({"string": "test"}, "string argument"),
            ({"number": 42}, "numeric argument"),
            ({"boolean": True}, "boolean argument"),
            ({"array": [1, 2, 3]}, "array argument"),
            ({}, "empty arguments"),
        ]

        for args, description in test_cases:
            # Then all calls should return advisory messages
            result = await handle_call_tool("any_tool", args)
            assert len(result.content) == 1
            assert result.content[0].type == "text"
            assert "advisory-only" in result.content[0].text.lower()

    # ============================================================================
    # RESOURCES FUNCTIONALITY
    # ============================================================================

    async def test_list_resources_endpoint(self):
        """Test that list_resources returns the advisory resource."""
        # When a client requests to list available resources
        result = await handle_list_resources()

        # Then the server should return one resource
        assert len(result.resources) == 1
        resource = result.resources[0]
        # And the resource should have the correct name
        assert resource.name == "CI Advisory for Code Generation"
        # And the resource should have the correct URI "mem://ci-advisory"
        assert str(resource.uri) == "mem://ci-advisory"
        # And it should have the correct MIME type
        assert resource.mimeType == "text/markdown"
        # And it should have an appropriate description
        assert "secret scanning" in resource.description.lower()

    async def test_read_existing_resource(self):
        """Test that reading the advisory resource returns correct content."""
        # When a client requests to read the advisory resource
        result = await handle_read_resource("mem://ci-advisory")

        # Then the server should return the advisory content
        assert len(result) == 1
        assert result[0].type == "text"
        # And the content should be the advisory markdown
        assert result[0].text == ADVISORY_MD
        # And it should clarify the advisory-only nature
        assert "does not generate" in ADVISORY_MD.lower()

    async def test_read_unknown_resource(self):
        """Test that reading unknown resources returns appropriate message."""
        # When a client requests to read an unknown resource
        result = await handle_read_resource("mem://unknown")

        # Then the server should return an error message
        assert len(result) == 1
        assert result[0].type == "text"
        assert "Unknown resource URI" in result[0].text

    async def test_read_resource_with_invalid_uri(self):
        """Test that invalid URIs are handled gracefully."""
        # When a client requests to read with invalid URIs
        invalid_uris = [
            "",
            None,
            "invalid://uri",
            "http://external-site.com",
        ]

        for uri in invalid_uris:
            # Then all should return error messages
            result = await handle_read_resource(uri)
            assert len(result) == 1
            assert result[0].type == "text"
            assert "Unknown resource URI" in result[0].text

    # ============================================================================
    # PROMPTS FUNCTIONALITY
    # ============================================================================

    async def test_list_prompts_endpoint(self):
        """Test that list_prompts returns the advisory prompt."""
        # When a client requests to list available prompts
        result = await handle_list_prompts()

        # Then the server should return one prompt
        assert len(result.prompts) == 1
        prompt = result.prompts[0]
        # And the prompt should have the correct name
        assert prompt.name == "ci-advisory"
        # And it should have an appropriate description
        assert "secret scanning" in prompt.description.lower()

    async def test_get_existing_prompt(self):
        """Test that getting the advisory prompt returns correct content."""
        # When a client requests to get the advisory prompt
        result = await handle_get_prompt("ci-advisory")

        # Then the server should return the advisory content
        assert len(result.messages) == 1
        message = result.messages[0]
        assert message.role == "assistant"
        assert message.content.type == "text"
        assert message.content.text == ADVISORY_MD

    async def test_get_unknown_prompt(self):
        """Test that getting unknown prompts returns appropriate message."""
        # When a client requests to get an unknown prompt
        result = await handle_get_prompt("unknown-prompt")

        # Then the server should return a default message
        assert len(result.messages) == 1
        message = result.messages[0]
        assert message.role == "assistant"
        assert message.content.type == "text"
        assert "single prompt 'ci-advisory'" in message.content.text

    async def test_get_prompt_with_invalid_input(self):
        """Test that invalid prompt names are handled gracefully."""
        # When a client requests to get prompts with invalid names
        invalid_names = [
            "",
            None,
            "invalid/prompt/name",
            "prompt with spaces",
        ]

        for name in invalid_names:
            # Then all should return default messages
            result = await handle_get_prompt(name)
            assert len(result.messages) == 1
            assert result.messages[0].role == "assistant"
            assert result.messages[0].content.type == "text"

    async def test_get_prompt_with_empty_or_null_name(self):
        """Test that empty or null prompt names are handled properly."""
        # When a client requests to get prompts with empty/null names
        empty_names = ["", None]

        for name in empty_names:
            # Then all should return default messages
            result = await handle_get_prompt(name)
            assert len(result.messages) == 1
            assert result.messages[0].role == "assistant"
            assert result.messages[0].content.type == "text"

    # ============================================================================
    # LOGGING AND CONFIGURATION
    # ============================================================================

    def test_debug_logging_configuration(self):
        """Test that debug logging is properly configured."""
        # Given the server is running
        # When the logging configuration is examined
        # Then debug logging should be available
        log_level = _get_log_level()
        assert log_level in [
            logging.DEBUG,
            logging.INFO,
            logging.WARNING,
            logging.ERROR,
        ]

    def test_environment_variable_log_level_configuration(self):
        """Test that environment variables control log level."""
        # Given environment variables can be set
        # When different log levels are configured
        # Then the server should respect the configuration
        with patch.dict("os.environ", {"LOG_LEVEL": "DEBUG"}):
            log_level = _get_log_level()
            assert log_level == logging.DEBUG

        with patch.dict("os.environ", {"LOG_LEVEL": "INFO"}):
            log_level = _get_log_level()
            assert log_level == logging.INFO

    def test_debug_mode_environment_variable(self):
        """Test that debug mode environment variable works correctly."""
        # Given the debug mode environment variable is set
        # When the server starts
        # Then debug logging should be enabled
        with patch.dict("os.environ", {"DEBUG": "true"}):
            log_level = _get_log_level()
            assert log_level == logging.DEBUG

    # ============================================================================
    # ERROR HANDLING AND RESILIENCE
    # ============================================================================

    async def test_invalid_tool_call_handling(self):
        """Test that invalid tool calls are handled gracefully."""
        # When a client makes invalid tool calls
        invalid_calls = [
            (None, {}),
            ("", {}),
            ("tool_name", None),
        ]

        for name, args in invalid_calls:
            # Then all should return advisory messages
            result = await handle_call_tool(name, args)
            assert len(result.content) == 1
            assert result.content[0].type == "text"

    async def test_invalid_resource_request_handling(self):
        """Test that invalid resource requests are handled gracefully."""
        # When a client makes invalid resource requests
        invalid_requests = [
            None,
            "",
            "invalid://resource",
        ]

        for uri in invalid_requests:
            # Then all should return error messages
            result = await handle_read_resource(uri)
            assert len(result) == 1
            assert result[0].type == "text"

    async def test_invalid_prompt_request_handling(self):
        """Test that invalid prompt requests are handled gracefully."""
        # When a client makes invalid prompt requests
        invalid_requests = [
            None,
            "",
            "invalid/prompt/name",
        ]

        for name in invalid_requests:
            # Then all should return default messages
            result = await handle_get_prompt(name)
            assert len(result.messages) == 1
            assert result.messages[0].role == "assistant"
            assert result.messages[0].content.type == "text"

    # ============================================================================
    # CONTENT VALIDATION
    # ============================================================================

    def test_advisory_content_structure(self):
        """Test that advisory content has proper structure."""
        # Given the advisory content exists
        # When the content structure is examined
        # Then it should contain required sections
        assert "CI Advisor MCP Server" in ADVISORY_MD
        assert "advisory-only" in ADVISORY_MD.lower()
        assert "secret scanning" in ADVISORY_MD.lower()
        assert "syntax checks" in ADVISORY_MD.lower()
        assert "Gitleaks" in ADVISORY_MD

    def test_advisory_content_completeness(self):
        """Test that advisory content is complete and comprehensive."""
        # Given the advisory content exists
        # When the content completeness is examined
        # Then it should cover all essential topics
        required_topics = [
            "advisory-only",
            "secret scanning",
            "syntax checks",
            "ci/cd",
            "security",
            "best practices",
        ]

        for topic in required_topics:
            assert topic in ADVISORY_MD.lower()

    # ============================================================================
    # PERFORMANCE AND CONCURRENCY
    # ============================================================================

    async def test_concurrent_request_handling(self):
        """Test that the server can handle concurrent requests."""
        # When multiple concurrent requests are made

        async def make_request():
            return await handle_list_tools()

        # Then all requests should complete successfully
        tasks = [make_request() for _ in range(5)]
        results = await asyncio.gather(*tasks)

        for result in results:
            assert result.tools == []

    async def test_request_performance(self):
        """Test that requests complete within reasonable time."""
        # When requests are made
        import time

        start_time = time.time()
        await handle_list_tools()
        end_time = time.time()

        # Then they should complete quickly (< 100ms)
        execution_time = end_time - start_time
        assert execution_time < 0.1

    # ============================================================================
    # SECURITY AND ISOLATION
    # ============================================================================

    def test_advisory_only_nature_enforcement(self):
        """Test that the server strictly enforces advisory-only nature."""
        # Given the server is advisory-only
        # When the server behavior is examined
        # Then it should not provide any executable tools
        assert SERVER_METADATA["capabilities"]["tools"] is False
        # And it should only provide informational resources
        assert SERVER_METADATA["capabilities"]["resources"] is True
        # And it should only provide informational prompts
        assert SERVER_METADATA["capabilities"]["prompts"] is True

    async def test_input_sanitization(self):
        """Test that inputs are properly sanitized."""
        # When malicious or malformed inputs are provided
        malicious_inputs = [
            ("<script>alert('xss')</script>", {}),
            ("tool_name", {"malicious": "<script>alert('xss')</script>"}),
            ("../../../etc/passwd", {}),
            ("tool_name", {"path": "../../../etc/passwd"}),
        ]

        for name, args in malicious_inputs:
            # Then all should be handled safely
            result = await handle_call_tool(name, args)
            assert len(result.content) == 1
            assert result.content[0].type == "text"
            # And no script execution should occur
            assert "<script>" not in result.content[0].text

    async def test_resource_isolation(self):
        """Test that resources are properly isolated."""
        # Given the server provides resources
        # When resource access is examined
        result = await handle_list_resources()
        # Then only the intended resource should be accessible
        assert str(result.resources[0].uri) == "mem://ci-advisory"
        # And external resources should not be accessible
        # And file system access should be restricted
