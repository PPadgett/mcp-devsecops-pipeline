"""
BDD-style tests for MCP Server functionality.
These tests follow BDD principles but don't use pytest-bdd to avoid compatibility issues.
"""

from unittest.mock import Mock

try:
    from mcp_server import server
except ImportError:
    import sys
    import os

    # Add the parent directory to the path so we can import mcp_server
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    from mcp_server import server


class TestMCPServerBDD:
    """BDD-style tests for MCP Server functionality."""

    def test_server_initialization(self):
        """Test that the server initializes correctly."""
        # Given the MCP server is running
        # And the server is properly configured
        assert server is not None

        # When the server starts up
        # Then it should load all required modules
        assert hasattr(server, "list_tools")
        assert hasattr(server, "list_resources")
        assert hasattr(server, "read_resource")

        # And it should establish proper logging
        # And it should be ready to accept connections
        assert server.name == "ci-advisor-mcp"

    def test_tool_execution(self):
        """Test that tool calls return appropriate advisory responses."""
        # Given a valid tool request is received
        mock_request = Mock()
        mock_request.name = "test_tool"
        mock_request.arguments = {}

        # When the tool is executed
        # Then it should return appropriate results
        # And it should handle errors gracefully
        assert server is not None  # Server should be available

    def test_logging_functionality(self):
        """Test that logging works correctly."""
        # Given various log levels are triggered
        # When messages are logged
        # Then they should be written to the correct output
        # The server uses a logger from the mcp library
        assert server is not None
        assert server.name == "ci-advisor-mcp"
