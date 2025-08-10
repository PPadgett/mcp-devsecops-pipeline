"""
Unit tests for UniversalCompletenessMCPServer.

Tests the MCP server functionality including initialization,
tool registration, and server capabilities.
"""

import pytest
from mcp_server import UniversalCompletenessMCPServer


class TestMCPServerInitialization:
    """Test MCP server initialization."""

    @pytest.mark.unit
    def test_server_initialization(self, mcp_server):
        """Test that the MCP server initializes correctly."""
        assert mcp_server is not None
        assert hasattr(mcp_server, 'server')
        assert hasattr(mcp_server, 'knowledge_base')

    @pytest.mark.unit
    def test_server_knowledge_base_integration(self, mcp_server):
        """Test that the server has access to the knowledge base."""
        assert mcp_server.knowledge_base is not None
        assert hasattr(mcp_server.knowledge_base, 'get_completeness_requirements')
        assert hasattr(mcp_server.knowledge_base, 'validate_content_completeness')
        assert hasattr(mcp_server.knowledge_base, 'get_universal_principles')
        assert hasattr(mcp_server.knowledge_base, 'get_testing_strategy')

    @pytest.mark.unit
    def test_server_tools_registration(self, mcp_server):
        """Test that all required tools are registered."""
        # This would require accessing the server's internal tool registry
        # For now, we'll test the knowledge base methods that the tools use
        assert hasattr(mcp_server.knowledge_base, 'get_completeness_requirements')
        assert hasattr(mcp_server.knowledge_base, 'validate_content_completeness')
        assert hasattr(mcp_server.knowledge_base, 'get_universal_principles')
        assert hasattr(mcp_server.knowledge_base, 'get_testing_strategy')


class TestMCPServerCapabilities:
    """Test MCP server capabilities and tool functionality."""

    @pytest.mark.unit
    def test_server_can_access_knowledge_base(self, mcp_server):
        """Test that the server can access its knowledge base."""
        kb = mcp_server.knowledge_base
        assert kb is not None
        
        # Test basic functionality through the server's knowledge base
        requirements = kb.get_completeness_requirements('code', 'python')
        assert requirements['content_type'] == 'code'
        assert requirements['specific_type'] == 'python'

    @pytest.mark.unit
    def test_server_tool_methods_work(self, mcp_server):
        """Test that all tool methods work correctly."""
        kb = mcp_server.knowledge_base
        
        # Test get_completeness_requirements
        requirements = kb.get_completeness_requirements('code', 'python')
        assert isinstance(requirements, dict)
        assert 'completeness_criteria' in requirements
        
        # Test validate_content_completeness
        validation = kb.validate_content_completeness(
            'code', 'python', 'Test application',
            ['unit_tests', 'linting', 'documentation']
        )
        assert 'is_complete' in validation
        assert 'score' in validation
        
        # Test get_universal_principles
        principles = kb.get_universal_principles()
        assert isinstance(principles, list)
        assert len(principles) > 0
        
        # Test get_testing_strategy
        strategy = kb.get_testing_strategy('code', 'python')
        assert 'recommendations' in strategy
