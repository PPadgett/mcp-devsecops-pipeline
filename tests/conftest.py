"""
Pytest configuration and shared fixtures for MCP Server tests.

This file contains fixtures that can be used across all test files.
"""

import pytest
from mcp_server import (
    UniversalCompletenessKnowledgeBase,
    UniversalCompletenessMCPServer,
)


@pytest.fixture
def knowledge_base():
    """Provide a fresh knowledge base for each test."""
    return UniversalCompletenessKnowledgeBase()


@pytest.fixture
def mcp_server():
    """Provide a fresh MCP server for each test."""
    return UniversalCompletenessMCPServer()


@pytest.fixture
def sample_content_types():
    """Provide sample content types for testing."""
    return [
        ("code", "python"),
        ("code", "javascript"),
        ("code", "java"),
        ("documentation", "markdown"),
        ("visual", "mermaid"),
        ("ui_ux", "react_components"),
        ("configuration", "terraform"),
    ]


@pytest.fixture
def sample_implemented_components():
    """Provide sample implemented components for testing."""
    return ["unit_tests", "linting", "documentation", "security_scan"]


@pytest.fixture
def minimal_components():
    """Provide minimal components for testing incomplete scenarios."""
    return ["unit_tests"]
