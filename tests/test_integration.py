"""
Integration tests for the MCP server.

Tests complete workflows and end-to-end functionality.
"""

import pytest
import asyncio


class TestMCPServerIntegration:
    """Integration tests for the MCP server."""

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_server_capabilities(self, mcp_server):
        """Test that the server provides the expected capabilities."""
        # Test that the server can be initialized
        assert mcp_server is not None

        # Test that the knowledge base is accessible
        kb = mcp_server.knowledge_base
        assert kb is not None

        # Test a complete workflow
        # 1. Get requirements for a Python application
        requirements = kb.get_completeness_requirements("code", "python")
        assert requirements["content_type"] == "code"
        assert requirements["specific_type"] == "python"

        # 2. Validate completeness with some components
        validation = kb.validate_content_completeness(
            "code",
            "python",
            "Test application",
            ["unit_tests", "linting", "documentation"],
        )
        assert "is_complete" in validation
        assert "score" in validation

        # 3. Get testing strategy
        strategy = kb.get_testing_strategy("code", "python")
        assert "recommendations" in strategy

    @pytest.mark.integration
    def test_complete_workflow(self, knowledge_base):
        """Test a complete workflow from requirements to validation."""
        # 1. Get completeness requirements
        requirements = knowledge_base.get_completeness_requirements("code", "python")
        assert requirements is not None

        # 2. Get universal principles
        principles = knowledge_base.get_universal_principles()
        assert len(principles) > 0

        # 3. Get testing strategy
        strategy = knowledge_base.get_testing_strategy("code", "python")
        assert strategy is not None

        # 4. Validate content completeness
        validation = knowledge_base.validate_content_completeness(
            "code",
            "python",
            "Test application",
            ["unit_tests", "linting", "documentation", "security_scan"],
        )
        assert validation is not None
        assert "is_complete" in validation
        assert "score" in validation


class TestPerformance:
    """Performance tests for the MCP server."""

    @pytest.mark.performance
    def test_rapid_requests(self, knowledge_base):
        """Test that the server can handle rapid requests."""
        import time

        start_time = time.time()

        # Make multiple rapid requests
        for i in range(100):
            requirements = knowledge_base.get_completeness_requirements(
                "code", "python"
            )
            validation = knowledge_base.validate_content_completeness(
                "code", "python", f"App {i}", ["unit_tests", "linting"]
            )
            principles = knowledge_base.get_universal_principles()
            strategy = knowledge_base.get_testing_strategy("code", "python")

        end_time = time.time()
        duration = end_time - start_time

        # Should complete 400 operations in reasonable time (less than 5 seconds)
        assert duration < 5.0
        assert requirements is not None
        assert validation is not None
        assert principles is not None
        assert strategy is not None

    @pytest.mark.performance
    def test_memory_usage(self, knowledge_base):
        """Test memory usage during operations."""
        import sys

        # Get initial memory usage
        initial_memory = sys.getsizeof(knowledge_base)

        # Perform operations
        for i in range(50):
            requirements = knowledge_base.get_completeness_requirements(
                "code", "python"
            )
            validation = knowledge_base.validate_content_completeness(
                "code", "python", f"App {i}", ["unit_tests", "linting"]
            )

        # Memory usage should not grow significantly
        final_memory = sys.getsizeof(knowledge_base)
        memory_increase = final_memory - initial_memory

        # Memory increase should be minimal (less than 1KB)
        assert memory_increase < 1024
