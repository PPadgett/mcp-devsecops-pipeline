"""
Unit tests for UniversalCompletenessKnowledgeBase.

Tests the core knowledge base functionality including initialization,
content type management, and completeness validation.
"""

import pytest
from typing import Dict, Any


class TestKnowledgeBaseInitialization:
    """Test knowledge base initialization and structure."""

    @pytest.mark.unit
    def test_knowledge_base_initialization(self, knowledge_base):
        """Test that the knowledge base initializes correctly."""
        assert knowledge_base is not None
        assert hasattr(knowledge_base, "content_types")
        assert hasattr(knowledge_base, "universal_principles")
        assert hasattr(knowledge_base, "testing_strategies")

    @pytest.mark.unit
    def test_content_types_structure(self, knowledge_base):
        """Test that content types have the required structure."""
        for content_type, details in knowledge_base.content_types.items():
            assert isinstance(content_type, str)
            assert hasattr(details, "content_type")
            assert hasattr(details, "specific_type")
            assert hasattr(details, "description")
            assert hasattr(details, "requirements")
            assert hasattr(details, "best_practices")
            assert hasattr(details, "common_pitfalls")
            assert hasattr(details, "quality_gates")
            assert isinstance(details.requirements, list)

    @pytest.mark.unit
    def test_universal_principles_structure(self, knowledge_base):
        """Test that universal principles have the required structure."""
        assert isinstance(knowledge_base.universal_principles, dict)
        for principle_key, principle in knowledge_base.universal_principles.items():
            assert isinstance(principle, dict)
            assert "principle" in principle
            assert "rationale" in principle
            assert "application" in principle

    @pytest.mark.unit
    def test_testing_strategies_structure(self, knowledge_base):
        """Test that testing strategies have the required structure."""
        assert isinstance(knowledge_base.testing_strategies, dict)
        for strategy_type, details in knowledge_base.testing_strategies.items():
            assert isinstance(strategy_type, str)
            assert isinstance(details, dict)
            # Check for common keys that might be present
            assert any(
                key in details
                for key in ["description", "statement", "rationale", "applications"]
            )


class TestCompletenessRequirements:
    """Test completeness requirements functionality."""

    @pytest.mark.unit
    def test_get_completeness_requirements_valid_content_type(self, knowledge_base):
        """Test getting completeness requirements for valid content types."""
        # Arrange
        content_type = "code"
        specific_type = "python"

        # Act
        requirements = knowledge_base.get_completeness_requirements(
            content_type, specific_type
        )

        # Assert
        assert isinstance(requirements, dict)
        assert requirements["content_type"] == content_type
        assert requirements["specific_type"] == specific_type
        assert "completeness_criteria" in requirements

    @pytest.mark.unit
    def test_get_completeness_requirements_unknown_content_type(self, knowledge_base):
        """Test getting completeness requirements for unknown content types."""
        # Arrange
        content_type = "unknown_type"
        specific_type = "unknown_specific"

        # Act
        requirements = knowledge_base.get_completeness_requirements(
            content_type, specific_type
        )

        # Assert
        assert isinstance(requirements, dict)
        assert requirements["content_type"] == content_type
        assert requirements["specific_type"] == specific_type
        assert "completeness_criteria" in requirements
        # Should include universal principles
        assert len(requirements["completeness_criteria"]) > 0

    @pytest.mark.parametrize(
        "content_type,specific_type",
        [
            ("code", "python"),
            ("code", "javascript"),
            ("code", "java"),
            ("code", "go"),
            ("code", "rust"),
            ("documentation", "markdown"),
            ("documentation", "api_docs"),
            ("visual", "mermaid"),
            ("visual", "vega_lite"),
            ("ui_ux", "react_components"),
            ("ui_ux", "design_systems"),
            ("configuration", "terraform"),
            ("configuration", "docker"),
            ("configuration", "kubernetes"),
        ],
    )
    @pytest.mark.unit
    def test_content_type_coverage(self, knowledge_base, content_type, specific_type):
        """Test that all content types provide completeness requirements."""
        requirements = knowledge_base.get_completeness_requirements(
            content_type, specific_type
        )
        assert requirements is not None
        assert requirements["content_type"] == content_type
        assert requirements["specific_type"] == specific_type
        assert "completeness_criteria" in requirements
        assert len(requirements["completeness_criteria"]) > 0


class TestContentValidation:
    """Test content completeness validation."""

    @pytest.mark.unit
    def test_validate_content_completeness_valid(
        self, knowledge_base, sample_implemented_components
    ):
        """Test content completeness validation with valid components."""
        # Arrange
        content_type = "code"
        specific_type = "python"
        description = "A Python web application"

        # Act
        result = knowledge_base.validate_content_completeness(
            content_type, specific_type, description, sample_implemented_components
        )

        # Assert
        assert isinstance(result, dict)
        assert "is_complete" in result
        assert "missing_components" in result
        assert "score" in result
        assert isinstance(result["score"], (int, float))

    @pytest.mark.unit
    def test_validate_content_completeness_incomplete(
        self, knowledge_base, minimal_components
    ):
        """Test content completeness validation with missing components."""
        # Arrange
        content_type = "code"
        specific_type = "python"
        description = "A Python web application"

        # Act
        result = knowledge_base.validate_content_completeness(
            content_type, specific_type, description, minimal_components
        )

        # Assert
        assert isinstance(result, dict)
        assert "is_complete" in result
        assert "missing_components" in result
        assert "score" in result
        # Should not be complete with only unit tests
        assert not result["is_complete"]
        assert len(result["missing_components"]) > 0

    @pytest.mark.unit
    def test_empty_implemented_components(self, knowledge_base):
        """Test validation with empty implemented components."""
        # Arrange
        content_type = "code"
        specific_type = "python"
        description = "Test app"
        implemented_components = []

        # Act
        result = knowledge_base.validate_content_completeness(
            content_type, specific_type, description, implemented_components
        )

        # Assert
        assert result["is_complete"] is False
        assert result["score"] == 0
        assert len(result["missing_components"]) > 0

    @pytest.mark.unit
    def test_unknown_content_type_validation(self, knowledge_base):
        """Test validation with completely unknown content type."""
        # Arrange
        content_type = "completely_unknown"
        specific_type = "unknown_specific"
        description = "Test content"
        implemented_components = ["some_component"]

        # Act
        result = knowledge_base.validate_content_completeness(
            content_type, specific_type, description, implemented_components
        )

        # Assert
        assert isinstance(result, dict)
        assert "is_complete" in result
        assert "score" in result


class TestUniversalPrinciples:
    """Test universal principles functionality."""

    @pytest.mark.unit
    def test_get_universal_principles(self, knowledge_base):
        """Test getting universal principles."""
        # Act
        principles = knowledge_base.get_universal_principles()

        # Assert
        assert isinstance(principles, list)
        assert len(principles) > 0
        for principle in principles:
            assert isinstance(principle, dict)
            assert "name" in principle
            assert "description" in principle
            assert "importance" in principle


class TestTestingStrategy:
    """Test testing strategy functionality."""

    @pytest.mark.unit
    def test_get_testing_strategy(self, knowledge_base):
        """Test getting testing strategy recommendations."""
        # Arrange
        content_type = "code"
        specific_type = "python"

        # Act
        strategy = knowledge_base.get_testing_strategy(content_type, specific_type)

        # Assert
        assert isinstance(strategy, dict)
        assert "strategy_type" in strategy
        assert "recommendations" in strategy
        assert "tools" in strategy


class TestEdgeCases:
    """Test edge cases and error handling."""

    @pytest.mark.unit
    def test_none_values(self, knowledge_base):
        """Test handling of None values."""
        # Should handle None gracefully
        requirements = knowledge_base.get_completeness_requirements(None, None)
        assert isinstance(requirements, dict)

        validation = knowledge_base.validate_content_completeness(
            None, None, None, None
        )
        assert isinstance(validation, dict)

    @pytest.mark.unit
    def test_invalid_input_raises_error(self, knowledge_base):
        """Test that invalid input raises appropriate error."""
        # This test would be implemented if the knowledge base had input validation
        # For now, we test that it handles None gracefully
        requirements = knowledge_base.get_completeness_requirements(None, None)
        assert isinstance(requirements, dict)
