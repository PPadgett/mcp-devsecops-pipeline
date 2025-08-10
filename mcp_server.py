#!/usr/bin/env python3
"""
Universal MCP Server for Content Completeness Best Practices

This server provides comprehensive knowledge about what makes ANY type of content
complete and production-ready, based on best practices extracted from CI/CD documentation.

The server acts as a "quality conscience" for AI/LLM agents, ensuring they implement
proper validation, testing, and documentation for any content they create.
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional
from dataclasses import dataclass

# MCP imports
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolResult,
    ListToolsResult,
    Tool,
    TextContent,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class CompletenessRequirement:
    """Represents a completeness requirement for any content type."""

    name: str
    purpose: str
    rationale: str
    required: bool
    impact: str  # "critical", "high", "medium", "low"
    validation_criteria: List[str]
    success_indicators: List[str]


@dataclass
class ContentTypeKnowledge:
    """Represents knowledge about completeness requirements for a content type."""

    content_type: str
    specific_type: str
    description: str
    requirements: List[CompletenessRequirement]
    best_practices: List[str]
    common_pitfalls: List[str]
    quality_gates: List[str]


class UniversalCompletenessKnowledgeBase:
    """Knowledge base containing universal completeness criteria for all content types."""

    def __init__(self):
        self.content_types = self._initialize_content_types()
        self.universal_principles = self._initialize_universal_principles()
        self.testing_strategies = self._initialize_testing_strategies()
        self.security_practices = self._initialize_security_practices()

    def _initialize_universal_principles(self) -> Dict[str, Any]:
        """Initialize universal principles that apply to all content types."""
        return {
            "shift_left": {
                "principle": "Validate and test early in the development process",
                "rationale": "Catching issues early reduces cost and improves quality",
                "application": "Apply validation and testing as soon as content is created",
            },
            "quality_gates": {
                "principle": "No content is complete without passing quality gates",
                "rationale": "Quality gates ensure consistent standards across all content",
                "application": "Define clear criteria for what constitutes 'complete' content",
            },
            "documentation_as_code": {
                "principle": "Treat documentation with the same rigor as code",
                "rationale": "Documentation is part of the deliverable and must be accurate",
                "application": "Validate, test, and version control all documentation",
            },
            "security_first": {
                "principle": "Security considerations must be addressed for all content",
                "rationale": "Security vulnerabilities can exist in any type of content",
                "application": "Include security validation in all content creation workflows",
            },
        }

    def _initialize_content_types(self) -> Dict[str, ContentTypeKnowledge]:
        """Initialize completeness requirements for all content types."""

        # Code Content Types
        code_types = {
            "scripting": ContentTypeKnowledge(
                content_type="code",
                specific_type="scripting",
                description="Scripts in Bash, PowerShell, Python, etc.",
                requirements=[
                    CompletenessRequirement(
                        name="Leak Detection",
                        purpose="Prevent secrets and credentials from entering the codebase",
                        rationale="Scripts often have elevated permissions and access sensitive data",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "No hardcoded secrets",
                            "No API keys in code",
                            "No passwords in plain text",
                        ],
                        success_indicators=[
                            "Clean secret scan",
                            "No credentials detected",
                            "Security validation passed",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Syntax Validation",
                        purpose="Ensure script is syntactically correct",
                        rationale="Syntax errors prevent script execution and can cause system issues",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "No syntax errors",
                            "Valid script structure",
                            "Proper language syntax",
                        ],
                        success_indicators=[
                            "Script parses successfully",
                            "No syntax warnings",
                            "Valid execution path",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Static Analysis",
                        purpose="Analyze code for quality and security issues",
                        rationale="Static analysis catches issues before runtime",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "No code quality issues",
                            "No security vulnerabilities",
                            "Style compliance",
                        ],
                        success_indicators=[
                            "Clean linting report",
                            "No security warnings",
                            "Style guidelines met",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Unit Testing",
                        purpose="Test individual functions and components",
                        rationale="Scripts handle critical tasks where errors can cause major issues",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "All functions tested",
                            "Edge cases covered",
                            "Error handling tested",
                        ],
                        success_indicators=[
                            "All tests pass",
                            "Good test coverage",
                            "No test failures",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Integration Testing",
                        purpose="Test script interactions with external systems",
                        rationale="Scripts interact with real systems that must be validated",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "External systems tested",
                            "API interactions validated",
                            "Database connections tested",
                        ],
                        success_indicators=[
                            "Integration tests pass",
                            "External systems work",
                            "End-to-end validation",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Provide usage and maintenance documentation",
                        rationale="Scripts need clear documentation for maintenance and usage",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Usage instructions provided",
                            "Code comments present",
                            "Examples included",
                        ],
                        success_indicators=[
                            "Clear documentation",
                            "Helpful examples",
                            "Maintenance guide",
                        ],
                    ),
                ],
                best_practices=[
                    "Always run syntax checks before execution",
                    "Use appropriate testing frameworks (BATS for Bash, Pester for PowerShell)",
                    "Scan for secrets in every commit",
                    "Test script execution in target environment",
                    "Document all parameters and options",
                    "Implement proper error handling",
                ],
                common_pitfalls=[
                    "Missing error handling",
                    "Hardcoded credentials",
                    "No input validation",
                    "Insufficient testing",
                    "Poor documentation",
                    "No security scanning",
                ],
                quality_gates=[
                    "Secret detection passed",
                    "Syntax validation passed",
                    "Static analysis clean",
                    "All tests passing",
                    "Documentation complete",
                    "Security scan clean",
                ],
            ),
            "interpreted": ContentTypeKnowledge(
                content_type="code",
                specific_type="interpreted",
                description="Applications in Python, JavaScript, Ruby, PHP, etc.",
                requirements=[
                    CompletenessRequirement(
                        name="Leak Detection",
                        purpose="Prevent secrets and credentials from entering the codebase",
                        rationale="Applications often handle sensitive data and user information",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "No hardcoded secrets",
                            "No API keys in code",
                            "No database passwords",
                        ],
                        success_indicators=[
                            "Clean secret scan",
                            "No credentials detected",
                            "Security validation passed",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Static Analysis",
                        purpose="Analyze code for quality and security issues",
                        rationale="Static analysis catches issues before runtime",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "No code quality issues",
                            "No security vulnerabilities",
                            "Style compliance",
                        ],
                        success_indicators=[
                            "Clean linting report",
                            "No security warnings",
                            "Style guidelines met",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Dependency Security",
                        purpose="Scan dependencies for known vulnerabilities",
                        rationale="Third-party libraries can introduce security vulnerabilities",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "No vulnerable dependencies",
                            "Dependencies up to date",
                            "Security scan clean",
                        ],
                        success_indicators=[
                            "No CVEs found",
                            "Dependencies secure",
                            "Security scan passed",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Unit Testing",
                        purpose="Test individual functions and components",
                        rationale="Unit tests ensure core logic works correctly",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "All functions tested",
                            "Good test coverage",
                            "Edge cases covered",
                        ],
                        success_indicators=[
                            "All tests pass",
                            "Coverage > 80%",
                            "No test failures",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Integration Testing",
                        purpose="Test component interactions and external systems",
                        rationale="Applications work with databases, APIs, and other services",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Database interactions tested",
                            "API endpoints tested",
                            "External services tested",
                        ],
                        success_indicators=[
                            "Integration tests pass",
                            "External systems work",
                            "End-to-end validation",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Security Testing",
                        purpose="Test application for security vulnerabilities",
                        rationale="Applications are often exposed to external threats",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "Authentication tested",
                            "Authorization validated",
                            "Input validation tested",
                        ],
                        success_indicators=[
                            "Security tests pass",
                            "No vulnerabilities found",
                            "Security scan clean",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Provide comprehensive documentation",
                        rationale="Applications need documentation for users and maintainers",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "API documentation complete",
                            "User guides provided",
                            "Code documentation present",
                        ],
                        success_indicators=[
                            "Clear documentation",
                            "Helpful examples",
                            "Complete API docs",
                        ],
                    ),
                ],
                best_practices=[
                    "Use virtual environments for Python",
                    "Lock dependency versions",
                    "Containerize for consistent deployment",
                    "Run security scans on dependencies",
                    "Implement comprehensive testing",
                    "Document all APIs and interfaces",
                ],
                common_pitfalls=[
                    "Insufficient testing",
                    "No security scanning",
                    "Poor error handling",
                    "Incomplete documentation",
                    "No dependency management",
                    "Missing input validation",
                ],
                quality_gates=[
                    "Secret detection passed",
                    "Static analysis clean",
                    "Dependencies secure",
                    "All tests passing",
                    "Security scan clean",
                    "Documentation complete",
                ],
            ),
            "compiled": ContentTypeKnowledge(
                content_type="code",
                specific_type="compiled",
                description="Applications in Java, C#, Go, Rust, etc.",
                requirements=[
                    CompletenessRequirement(
                        name="Leak Detection",
                        purpose="Prevent secrets and credentials from entering the codebase",
                        rationale="Compiled applications often handle sensitive business data",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "No hardcoded secrets",
                            "No API keys in code",
                            "No database passwords",
                        ],
                        success_indicators=[
                            "Clean secret scan",
                            "No credentials detected",
                            "Security validation passed",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Static Analysis",
                        purpose="Analyze code for quality and security issues",
                        rationale="Static analysis catches issues before compilation",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "No code quality issues",
                            "No security vulnerabilities",
                            "Style compliance",
                        ],
                        success_indicators=[
                            "Clean static analysis",
                            "No security warnings",
                            "Style guidelines met",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Build Validation",
                        purpose="Ensure code compiles and builds successfully",
                        rationale="Compilation errors prevent deployment",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "Code compiles successfully",
                            "No build errors",
                            "Dependencies resolved",
                        ],
                        success_indicators=[
                            "Build successful",
                            "No compilation errors",
                            "Artifacts created",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Unit Testing",
                        purpose="Test individual components and classes",
                        rationale="Unit tests ensure core logic works correctly",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "All classes tested",
                            "Good test coverage",
                            "Edge cases covered",
                        ],
                        success_indicators=[
                            "All tests pass",
                            "Coverage > 80%",
                            "No test failures",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Integration Testing",
                        purpose="Test component interactions and external systems",
                        rationale="Applications work with databases, APIs, and other services",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Database interactions tested",
                            "API endpoints tested",
                            "External services tested",
                        ],
                        success_indicators=[
                            "Integration tests pass",
                            "External systems work",
                            "End-to-end validation",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Security Testing",
                        purpose="Test application for security vulnerabilities",
                        rationale="Compiled applications are often deployed in production environments",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "Authentication tested",
                            "Authorization validated",
                            "Input validation tested",
                        ],
                        success_indicators=[
                            "Security tests pass",
                            "No vulnerabilities found",
                            "Security scan clean",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Provide comprehensive documentation",
                        rationale="Compiled applications need documentation for users and maintainers",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "API documentation complete",
                            "User guides provided",
                            "Code documentation present",
                        ],
                        success_indicators=[
                            "Clear documentation",
                            "Helpful examples",
                            "Complete API docs",
                        ],
                    ),
                ],
                best_practices=[
                    "Separate build and test stages",
                    "Use dependency management tools",
                    "Generate comprehensive test reports",
                    "Validate binary artifacts",
                    "Implement proper logging",
                    "Document all APIs and interfaces",
                ],
                common_pitfalls=[
                    "Insufficient testing",
                    "No security scanning",
                    "Poor error handling",
                    "Incomplete documentation",
                    "No dependency management",
                    "Missing input validation",
                ],
                quality_gates=[
                    "Secret detection passed",
                    "Static analysis clean",
                    "Build successful",
                    "All tests passing",
                    "Security scan clean",
                    "Documentation complete",
                ],
            ),
        }

        # Documentation Content Types
        doc_types = {
            "markdown": ContentTypeKnowledge(
                content_type="documentation",
                specific_type="markdown",
                description="Markdown documentation files",
                requirements=[
                    CompletenessRequirement(
                        name="Syntax Validation",
                        purpose="Ensure markdown renders correctly",
                        rationale="Broken markdown fails to display properly",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Valid markdown syntax",
                            "No broken links",
                            "Proper formatting",
                        ],
                        success_indicators=[
                            "Markdown renders correctly",
                            "All links work",
                            "Formatting consistent",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Content Accuracy",
                        purpose="Ensure information is accurate and up-to-date",
                        rationale="Incorrect documentation misleads users and causes errors",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Information accurate",
                            "Examples work",
                            "Instructions clear",
                        ],
                        success_indicators=[
                            "Content verified",
                            "Examples tested",
                            "Instructions clear",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Completeness",
                        purpose="Ensure all necessary information is included",
                        rationale="Incomplete documentation leaves users confused",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "All topics covered",
                            "No missing sections",
                            "Complete examples",
                        ],
                        success_indicators=[
                            "All topics covered",
                            "Complete examples",
                            "No missing information",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Readability",
                        purpose="Ensure documentation is clear and understandable",
                        rationale="Unclear documentation fails to serve its purpose",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Clear writing",
                            "Logical structure",
                            "Appropriate audience level",
                        ],
                        success_indicators=[
                            "Clear writing",
                            "Logical structure",
                            "Appropriate complexity",
                        ],
                    ),
                ],
                best_practices=[
                    "Use clear, concise language",
                    "Include practical examples",
                    "Maintain logical structure",
                    "Test all code examples",
                    "Keep links updated",
                    "Review for accuracy",
                ],
                common_pitfalls=[
                    "Outdated information",
                    "Broken links",
                    "Poor structure",
                    "Missing examples",
                    "Unclear writing",
                    "Incomplete coverage",
                ],
                quality_gates=[
                    "Syntax validation passed",
                    "All links working",
                    "Content accurate",
                    "Examples tested",
                    "Structure logical",
                    "Readability good",
                ],
            ),
            "api_documentation": ContentTypeKnowledge(
                content_type="documentation",
                specific_type="api_documentation",
                description="API documentation and specifications",
                requirements=[
                    CompletenessRequirement(
                        name="API Specification",
                        purpose="Provide complete API specification",
                        rationale="API documentation must be complete for integration",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "All endpoints documented",
                            "Request/response schemas",
                            "Authentication details",
                        ],
                        success_indicators=[
                            "Complete API spec",
                            "All endpoints covered",
                            "Schemas documented",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Examples",
                        purpose="Provide working examples for all endpoints",
                        rationale="Examples help developers understand how to use the API",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Examples for all endpoints",
                            "Working code samples",
                            "Error examples",
                        ],
                        success_indicators=[
                            "All endpoints have examples",
                            "Examples tested",
                            "Error cases covered",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Testing",
                        purpose="Test all documented endpoints",
                        rationale="API documentation must match actual implementation",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "All endpoints tested",
                            "Examples verified",
                            "Responses validated",
                        ],
                        success_indicators=[
                            "All endpoints work",
                            "Examples verified",
                            "Documentation accurate",
                        ],
                    ),
                ],
                best_practices=[
                    "Use OpenAPI/Swagger specifications",
                    "Include authentication examples",
                    "Document error responses",
                    "Provide SDK examples",
                    "Keep documentation in sync with code",
                    "Test all examples",
                ],
                common_pitfalls=[
                    "Outdated documentation",
                    "Missing error cases",
                    "No authentication examples",
                    "Incomplete schemas",
                    "Untested examples",
                    "Poor structure",
                ],
                quality_gates=[
                    "Complete API spec",
                    "All examples tested",
                    "Authentication documented",
                    "Error cases covered",
                    "Schemas complete",
                    "Documentation accurate",
                ],
            ),
        }

        # Diagram Content Types
        diagram_types = {
            "mermaid": ContentTypeKnowledge(
                content_type="diagram",
                specific_type="mermaid",
                description="Mermaid diagrams and flowcharts",
                requirements=[
                    CompletenessRequirement(
                        name="Syntax Validation",
                        purpose="Ensure diagram renders correctly",
                        rationale="Broken diagrams fail to communicate information",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Valid mermaid syntax",
                            "Diagram renders",
                            "No syntax errors",
                        ],
                        success_indicators=[
                            "Diagram renders correctly",
                            "No syntax errors",
                            "Visual output generated",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Content Accuracy",
                        purpose="Ensure diagram accurately represents the system",
                        rationale="Incorrect diagrams mislead stakeholders and developers",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Accurate representation",
                            "Correct relationships",
                            "Valid flow",
                        ],
                        success_indicators=[
                            "Diagram accurate",
                            "Relationships correct",
                            "Flow logical",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Provide explanation of the diagram",
                        rationale="Diagrams need context to be understood",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Diagram explained",
                            "Elements defined",
                            "Context provided",
                        ],
                        success_indicators=[
                            "Clear explanation",
                            "Elements defined",
                            "Context provided",
                        ],
                    ),
                ],
                best_practices=[
                    "Use clear, descriptive labels",
                    "Keep diagrams simple and focused",
                    "Include legend for complex diagrams",
                    "Test diagram rendering",
                    "Provide context and explanation",
                    "Keep diagrams updated",
                ],
                common_pitfalls=[
                    "Overly complex diagrams",
                    "Unclear labels",
                    "Missing context",
                    "Outdated information",
                    "Syntax errors",
                    "Poor layout",
                ],
                quality_gates=[
                    "Syntax validation passed",
                    "Diagram renders correctly",
                    "Content accurate",
                    "Documentation provided",
                    "Layout clear",
                    "Context included",
                ],
            ),
            "vega_lite": ContentTypeKnowledge(
                content_type="diagram",
                specific_type="vega_lite",
                description="Vega-Lite data visualizations",
                requirements=[
                    CompletenessRequirement(
                        name="Syntax Validation",
                        purpose="Ensure visualization renders correctly",
                        rationale="Broken visualizations fail to communicate data insights",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Valid Vega-Lite syntax",
                            "Chart renders",
                            "No syntax errors",
                        ],
                        success_indicators=[
                            "Chart renders correctly",
                            "No syntax errors",
                            "Visual output generated",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Data Validation",
                        purpose="Ensure data is properly formatted and valid",
                        rationale="Invalid data produces incorrect visualizations",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Data format correct",
                            "No missing values",
                            "Data types appropriate",
                        ],
                        success_indicators=[
                            "Data valid",
                            "Format correct",
                            "Types appropriate",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Accessibility",
                        purpose="Ensure visualization is accessible",
                        rationale="Visualizations must be accessible to all users",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Color contrast adequate",
                            "Alt text provided",
                            "Keyboard navigation",
                        ],
                        success_indicators=[
                            "Accessible design",
                            "Alt text included",
                            "Navigation works",
                        ],
                    ),
                ],
                best_practices=[
                    "Use appropriate chart types",
                    "Include clear titles and labels",
                    "Provide data source information",
                    "Test with different data sets",
                    "Ensure accessibility",
                    "Keep visualizations simple",
                ],
                common_pitfalls=[
                    "Inappropriate chart types",
                    "Poor color choices",
                    "Missing labels",
                    "Inaccessible design",
                    "Complex visualizations",
                    "No data source",
                ],
                quality_gates=[
                    "Syntax validation passed",
                    "Chart renders correctly",
                    "Data valid",
                    "Accessibility met",
                    "Labels clear",
                    "Source documented",
                ],
            ),
        }

        # UI/UX Content Types
        ui_types = {
            "react_component": ContentTypeKnowledge(
                content_type="ui_component",
                specific_type="react_component",
                description="React functional components",
                requirements=[
                    CompletenessRequirement(
                        name="Prop Validation",
                        purpose="Validate component props",
                        rationale="Invalid props cause runtime errors",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Props validated",
                            "TypeScript types correct",
                            "Default props defined",
                        ],
                        success_indicators=[
                            "Props validated",
                            "Types correct",
                            "Defaults set",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Unit Testing",
                        purpose="Test component behavior and props",
                        rationale="UI components are user-facing and must work correctly",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Component behavior tested",
                            "Props tested",
                            "Edge cases covered",
                        ],
                        success_indicators=[
                            "All tests pass",
                            "Behavior correct",
                            "Edge cases handled",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Accessibility",
                        purpose="Ensure component is accessible",
                        rationale="Accessibility is a legal and ethical requirement",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "ARIA labels present",
                            "Keyboard navigation",
                            "Screen reader support",
                        ],
                        success_indicators=[
                            "Accessible design",
                            "Navigation works",
                            "Screen reader friendly",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Document component usage and props",
                        rationale="Other developers need to understand how to use the component",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Usage documented",
                            "Props explained",
                            "Examples provided",
                        ],
                        success_indicators=[
                            "Clear documentation",
                            "Props explained",
                            "Examples included",
                        ],
                    ),
                ],
                best_practices=[
                    "Use TypeScript for type safety",
                    "Implement proper error boundaries",
                    "Include accessibility features",
                    "Write comprehensive tests",
                    "Document all props and usage",
                    "Follow React best practices",
                ],
                common_pitfalls=[
                    "No prop validation",
                    "Poor accessibility",
                    "Insufficient testing",
                    "No documentation",
                    "No error handling",
                    "Poor performance",
                ],
                quality_gates=[
                    "Props validated",
                    "All tests passing",
                    "Accessibility met",
                    "Documentation complete",
                    "Error handling present",
                    "Performance acceptable",
                ],
            )
        }

        # Configuration Content Types
        config_types = {
            "terraform": ContentTypeKnowledge(
                content_type="configuration",
                specific_type="terraform",
                description="Terraform infrastructure configurations",
                requirements=[
                    CompletenessRequirement(
                        name="Syntax Validation",
                        purpose="Ensure Terraform configuration is valid",
                        rationale="Invalid configurations prevent infrastructure deployment",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "Valid HCL syntax",
                            "No syntax errors",
                            "Proper formatting",
                        ],
                        success_indicators=[
                            "Configuration valid",
                            "No syntax errors",
                            "Formatting correct",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Security Validation",
                        purpose="Ensure infrastructure is secure",
                        rationale="Infrastructure security is critical for system safety",
                        required=True,
                        impact="critical",
                        validation_criteria=[
                            "Security best practices",
                            "No exposed resources",
                            "Proper access controls",
                        ],
                        success_indicators=[
                            "Security scan clean",
                            "No vulnerabilities",
                            "Access controls set",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Testing",
                        purpose="Test infrastructure configuration",
                        rationale="Infrastructure changes can affect entire systems",
                        required=True,
                        impact="high",
                        validation_criteria=[
                            "Plan validation",
                            "Resource testing",
                            "Integration testing",
                        ],
                        success_indicators=[
                            "Plan successful",
                            "Resources valid",
                            "Integration works",
                        ],
                    ),
                    CompletenessRequirement(
                        name="Documentation",
                        purpose="Document infrastructure configuration",
                        rationale="Infrastructure needs clear documentation for maintenance",
                        required=True,
                        impact="medium",
                        validation_criteria=[
                            "Architecture documented",
                            "Resources explained",
                            "Deployment guide",
                        ],
                        success_indicators=[
                            "Architecture clear",
                            "Resources documented",
                            "Deployment guide",
                        ],
                    ),
                ],
                best_practices=[
                    "Use modules for reusability",
                    "Implement proper state management",
                    "Include security best practices",
                    "Test with terraform plan",
                    "Document all resources",
                    "Use version constraints",
                ],
                common_pitfalls=[
                    "No state management",
                    "Poor security practices",
                    "No testing",
                    "Incomplete documentation",
                    "No version constraints",
                    "Hardcoded values",
                ],
                quality_gates=[
                    "Syntax validation passed",
                    "Security scan clean",
                    "Plan successful",
                    "Documentation complete",
                    "State managed",
                    "Resources documented",
                ],
            )
        }

        return {**code_types, **doc_types, **diagram_types, **ui_types, **config_types}

    def _initialize_testing_strategies(self) -> Dict[str, Any]:
        """Initialize testing strategies and decision frameworks."""
        return {
            "test_pyramid": {
                "description": (
                    "Testing strategy with more unit tests, fewer integration tests, "
                    "and even fewer E2E tests"
                ),
                "unit_tests": {
                    "percentage": "70%",
                    "description": "Fast, isolated tests of individual components",
                    "rationale": "Ensures core logic works correctly in isolation",
                },
                "integration_tests": {
                    "percentage": "20%",
                    "description": "Tests of component interactions",
                    "rationale": "Ensures components work together correctly",
                },
                "e2e_tests": {
                    "percentage": "10%",
                    "description": "End-to-end user workflow tests",
                    "rationale": "Ensures complete user journeys work",
                },
            },
            "universal_testing_principle": {
                "statement": "All content types require some form of validation and testing",
                "rationale": "Quality is universal - no content should be considered complete without validation",
                "applications": {
                    "code": "Unit tests, integration tests, security tests",
                    "documentation": "Readability tests, link validation, content accuracy checks",
                    "diagrams": "Syntax validation, content accuracy review, rendering tests",
                    "ui_components": "Component tests, accessibility tests, visual regression tests",
                    "configurations": "Syntax validation, security scanning, plan testing",
                },
            },
        }

    def _initialize_security_practices(self) -> Dict[str, Any]:
        """Initialize security best practices and requirements."""
        return {
            "universal_security_principle": {
                "statement": "All content types can have security implications",
                "rationale": (
                    "Security is not just about code — documentation, diagrams, and "
                    "configurations can also pose security risks"
                ),
                "applications": {
                    "code": "Secret detection, SAST, DAST, dependency scanning",
                    "documentation": "No sensitive information, secure links, access controls",
                    "diagrams": "No sensitive data in diagrams, secure rendering",
                    "ui_components": "Input validation, XSS prevention, secure communication",
                    "configurations": "Security scanning, access controls, secret management",
                },
            },
            "shift_left_security": {
                "principle": "Integrate security early in the content creation process",
                "rationale": "Security issues are easier and cheaper to fix when caught early",
                "practices": [
                    "Secret detection in every commit",
                    "Security validation in CI/CD",
                    "Access control validation",
                    "Input validation testing",
                ],
            },
        }

    def get_completeness_requirements(
        self, content_type: str, specific_type: str
    ) -> Dict[str, Any]:
        """Get completeness requirements for a specific content type."""
        # Find the best matching content type
        best_match = None
        for key, content_knowledge in self.content_types.items():
            if (
                content_knowledge.content_type == content_type
                and content_knowledge.specific_type == specific_type
            ):
                best_match = content_knowledge
                break

        if not best_match:
            # Return universal requirements for unknown types
            return {
                "content_type": content_type,
                "specific_type": specific_type,
                "completeness_criteria": [
                    "Basic validation",
                    "Documentation",
                    "Testing",
                    "Security review",
                ],
                "message": f"No specific requirements found for {content_type}/{specific_type}, using universal criteria",
            }

        return {
            "content_type": best_match.content_type,
            "specific_type": best_match.specific_type,
            "completeness_criteria": [req.name for req in best_match.requirements],
            "requirements": [
                {
                    "name": req.name,
                    "purpose": req.purpose,
                    "required": req.required,
                    "impact": req.impact,
                }
                for req in best_match.requirements
            ],
            "best_practices": best_match.best_practices,
            "quality_gates": best_match.quality_gates,
        }

    def validate_content_completeness(
        self,
        content_type: str,
        specific_type: str,
        content_description: str,
        implemented_components: List[str],
    ) -> Dict[str, Any]:
        """Validate if content meets completeness criteria."""
        # Handle None values
        if content_type is None:
            content_type = "unknown"
        if specific_type is None:
            specific_type = "unknown"
        if implemented_components is None:
            implemented_components = []

        requirements = self.get_completeness_requirements(content_type, specific_type)

        if "requirements" not in requirements:
            # For unknown types, use basic validation
            score: int = len(implemented_components) * 25  # 25 points per component
            is_complete = score >= 75
            missing_components_basic = (
                ["validation", "documentation", "testing", "security"]
                if not is_complete
                else []
            )

            return {
                "is_complete": is_complete,
                "score": min(score, 100),
                "missing_components": missing_components_basic,
                "implemented_components": implemented_components,
            }

        # Calculate score based on implemented requirements
        total_requirements = len(requirements["requirements"])
        implemented_count = 0
        missing_components: List[str] = []

        for req in requirements["requirements"]:
            req_name_lower = req["name"].lower()
            if any(
                comp.lower() in req_name_lower or req_name_lower in comp.lower()
                for comp in implemented_components
            ):
                implemented_count += 1
            else:
                missing_components.append(req["name"])

        percent_score: float = (
            (implemented_count / total_requirements) * 100
            if total_requirements > 0
            else 0.0
        )
        is_complete = percent_score >= 80  # 80% threshold for completeness

        return {
            "is_complete": is_complete,
            "score": percent_score,
            "missing_components": missing_components,
            "implemented_components": implemented_components,
            "total_requirements": total_requirements,
            "implemented_requirements": implemented_count,
        }

    def get_universal_principles(self) -> List[Dict[str, str]]:
        """Get universal principles that apply to all content types."""
        principles = []
        for key, principle in self.universal_principles.items():
            principles.append(
                {
                    "name": key,
                    "description": principle["principle"],
                    "importance": "high",  # All universal principles are high importance
                }
            )
        return principles

    def get_testing_strategy(
        self, content_type: str, specific_type: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get testing strategy recommendations for a content type."""
        strategy_type = "test_pyramid"

        if strategy_type in self.testing_strategies:
            strategy = self.testing_strategies[strategy_type]
            return {
                "strategy_type": strategy_type,
                "recommendations": strategy,
                "tools": [
                    "Unit testing frameworks",
                    "Integration testing tools",
                    "End-to-end testing platforms",
                    "Code coverage tools",
                ],
            }

        # Fallback strategy
        return {
            "strategy_type": "basic_testing",
            "recommendations": {
                "description": "Basic testing approach for any content type",
                "unit_tests": {
                    "description": "Test individual components",
                    "percentage": "60%",
                },
                "integration_tests": {
                    "description": "Test component interactions",
                    "percentage": "30%",
                },
                "e2e_tests": {
                    "description": "Test complete workflows",
                    "percentage": "10%",
                },
            },
            "tools": ["Basic testing tools"],
        }


class UniversalCompletenessMCPServer:
    """MCP Server that provides universal completeness criteria for any content type."""

    def __init__(self):
        self.server = Server("universal-cicd-pipeline-testing-completeness-server")
        self.knowledge_base = UniversalCompletenessKnowledgeBase()
        self._setup_tools()

    def _setup_tools(self):
        """Setup all available tools for the MCP server."""

        # Define the tools
        tools = [
            Tool(
                name="get_completeness_requirements",
                description="Get CI/CD pipeline testing requirements for ANY type of content creation",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "content_type": {
                            "type": "string",
                            "enum": [
                                "code",
                                "documentation",
                                "diagram",
                                "ui_component",
                                "configuration",
                            ],
                            "description": "Type of content being created",
                        },
                        "specific_type": {
                            "type": "string",
                            "description": "Specific type (e.g., 'python_api', 'mermaid_flowchart', 'react_component')",
                        },
                        "purpose": {
                            "type": "string",
                            "enum": [
                                "production",
                                "prototype",
                                "documentation",
                                "testing",
                            ],
                            "description": "Purpose of the content",
                        },
                    },
                    "required": ["content_type", "specific_type"],
                },
            ),
            Tool(
                name="validate_content_completeness",
                description="Validate if ANY content meets CI/CD pipeline testing criteria",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "content_description": {
                            "type": "string",
                            "description": "Description of what was implemented",
                        },
                        "content_type": {"type": "string"},
                        "specific_type": {"type": "string"},
                        "implemented_components": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "List of components that were implemented",
                        },
                    },
                    "required": [
                        "content_description",
                        "content_type",
                        "specific_type",
                    ],
                },
            ),
            Tool(
                name="get_universal_principles",
                description="Get universal CI/CD pipeline principles that apply to all content types",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "principle_type": {
                            "type": "string",
                            "enum": [
                                "shift_left",
                                "quality_gates",
                                "documentation_as_code",
                                "security_first",
                            ],
                            "description": "Type of principle to retrieve",
                        }
                    },
                },
            ),
            Tool(
                name="get_testing_strategy",
                description="Get CI/CD pipeline testing strategy recommendations for any content type",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "content_type": {"type": "string"},
                        "complexity": {
                            "type": "string",
                            "enum": ["simple", "medium", "complex"],
                            "description": "Complexity of the content",
                        },
                    },
                    "required": ["content_type"],
                },
            ),
        ]

        # Register the list_tools handler
        @self.server.list_tools()
        async def handle_list_tools() -> ListToolsResult:
            """List all available tools."""
            return ListToolsResult(tools=tools)

        # Expose handler for testing/coverage
        self._handle_list_tools = handle_list_tools

        # Register the call_tool handler
        @self.server.call_tool()
        async def handle_call_tool(
            name: str, arguments: Dict[str, Any]
        ) -> CallToolResult:
            """Handle tool calls."""
            try:
                if name == "get_completeness_requirements":
                    return await self._get_completeness_requirements(arguments)
                elif name == "validate_content_completeness":
                    return await self._validate_content_completeness(arguments)
                elif name == "get_universal_principles":
                    return await self._get_universal_principles(arguments)
                elif name == "get_testing_strategy":
                    return await self._get_testing_strategy(arguments)
                else:
                    raise ValueError(f"Unknown tool: {name}")
            except Exception as e:
                logger.error(f"Error in tool {name}: {e}")
                return CallToolResult(
                    content=[TextContent(type="text", text=f"Error: {str(e)}")]
                )

        # Expose handler for testing/coverage
        self._handle_call_tool = handle_call_tool

    async def _get_completeness_requirements(
        self, arguments: Dict[str, Any]
    ) -> CallToolResult:
        """Get completeness requirements for any content type."""
        content_type = arguments.get("content_type")
        specific_type = arguments.get("specific_type")
        purpose = arguments.get("purpose", "production")

        # Find the appropriate content type knowledge
        content_knowledge = None
        for key, knowledge in self.knowledge_base.content_types.items():
            if (
                knowledge.content_type == content_type
                and knowledge.specific_type == specific_type
            ):
                content_knowledge = knowledge
                break

        if not content_knowledge:
            # Try to find a close match
            for key, knowledge in self.knowledge_base.content_types.items():
                if knowledge.content_type == content_type:
                    content_knowledge = knowledge
                    break

        if not content_knowledge:
            raise ValueError(
                f"No completeness requirements found for {content_type}/{specific_type}"
            )

        # Build response
        response = {
            "content_type": content_type,
            "specific_type": specific_type,
            "purpose": purpose,
            "description": content_knowledge.description,
            "requirements": [],
            "best_practices": content_knowledge.best_practices,
            "common_pitfalls": content_knowledge.common_pitfalls,
            "quality_gates": content_knowledge.quality_gates,
            "universal_principles": self.knowledge_base.universal_principles,
        }

        # Add requirements with purpose-specific adjustments
        for req in content_knowledge.requirements:
            requirement_info = {
                "name": req.name,
                "purpose": req.purpose,
                "rationale": req.rationale,
                "required": req.required,
                "impact": req.impact,
                "validation_criteria": req.validation_criteria,
                "success_indicators": req.success_indicators,
            }

            # Adjust requirements based on purpose
            if purpose == "prototype" and req.impact in ["medium", "low"]:
                requirement_info["required"] = False
                requirement_info["note"] = (
                    "Optional for prototype, required for production"
                )

            response["requirements"].append(requirement_info)

        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(response, indent=2))]
        )

    async def _validate_content_completeness(
        self, arguments: Dict[str, Any]
    ) -> CallToolResult:
        """Validate if content meets completeness criteria."""
        content_description = arguments.get("content_description")
        content_type = arguments.get("content_type")
        specific_type = arguments.get("specific_type")
        implemented_components = arguments.get("implemented_components", [])

        # Build requirements from the knowledge base (fallback-friendly)
        kb_requirements = self.knowledge_base.get_completeness_requirements(
            content_type, specific_type
        )

        # Validate completeness
        present_requirements: List[Dict[str, Any]] = []
        missing_requirements: List[Dict[str, Any]] = []
        recommendations: List[str] = []
        quality_gate_status: Dict[str, str] = {}

        validation_result: Dict[str, Any] = {
            "content_type": content_type,
            "specific_type": specific_type,
            "overall_complete": True,
            "missing_requirements": missing_requirements,
            "present_requirements": present_requirements,
            "recommendations": recommendations,
            "quality_gate_status": quality_gate_status,
        }

        # Check each requirement
        for req in kb_requirements.get("requirements", []):
            # Adapt to dict-based requirement structure
            req_name = req.get("name", "")
            req_required = req.get("required", True)
            if req_required:
                # Simple met check based on keywords/name
                name_lower = req_name.lower()
                has_component = any(
                    name_lower in (comp or "").lower()
                    or (comp or "").lower() in name_lower
                    for comp in implemented_components
                )
                has_desc = (
                    isinstance(content_description, str)
                    and name_lower in content_description.lower()
                )
                requirement_met = bool(has_component or has_desc)

                if requirement_met:
                    present_requirements.append(
                        {
                            "name": req_name,
                            "status": "implemented",
                            "impact": req.get("impact", ""),
                        }
                    )
                    quality_gate_status[req_name] = "passed"
                else:
                    missing_requirements.append(
                        {
                            "name": req_name,
                            "impact": req.get("impact", ""),
                            "rationale": req.get("rationale", ""),
                            "validation_criteria": req.get("validation_criteria", []),
                        }
                    )
                    quality_gate_status[req_name] = "failed"
                    validation_result["overall_complete"] = False
                    recommendations.append(
                        f"Implement {req_name}: {req.get('purpose', '')}"
                    )

        # Add universal principles check
        for (
            principle_name,
            principle,
        ) in self.knowledge_base.universal_principles.items():
            validation_result["universal_principles"] = {
                principle_name: {
                    "principle": principle["principle"],
                    "rationale": principle["rationale"],
                    "application": principle["application"],
                }
            }

        return CallToolResult(
            content=[
                TextContent(type="text", text=json.dumps(validation_result, indent=2))
            ]
        )

    def _check_requirement_met(
        self,
        requirement: CompletenessRequirement,
        implemented_components: List[str],
        content_description: str,
    ) -> bool:
        """Check if a requirement is met based on implemented components and description."""
        # Simple keyword-based checking - in a real implementation, this would be more sophisticated
        requirement_keywords = {
            "Leak Detection": ["secret", "leak", "credential", "scan", "security"],
            "Syntax Validation": ["syntax", "parse", "validate", "lint"],
            "Static Analysis": ["static", "analysis", "lint", "quality"],
            "Unit Testing": ["unit", "test", "testing", "pytest", "jest"],
            "Integration Testing": ["integration", "test", "api", "database"],
            "Security Testing": ["security", "vulnerability", "scan", "sast", "dast"],
            "Documentation": ["documentation", "doc", "readme", "comment"],
            "Accessibility": ["accessibility", "aria", "screen reader", "keyboard"],
            "Content Accuracy": ["accuracy", "verify", "validate", "correct"],
            "Completeness": ["complete", "full", "comprehensive", "all"],
            "Readability": ["readable", "clear", "understandable", "simple"],
        }

        keywords = requirement_keywords.get(
            requirement.name, [requirement.name.lower()]
        )

        # Check implemented components
        for component in implemented_components:
            if any(keyword.lower() in component.lower() for keyword in keywords):
                return True

        # Check content description
        if any(keyword.lower() in content_description.lower() for keyword in keywords):
            return True

        return False

    async def _get_universal_principles(
        self, arguments: Dict[str, Any]
    ) -> CallToolResult:
        """Get universal principles that apply to all content types."""
        principle_type = arguments.get("principle_type")

        if principle_type:
            if principle_type in self.knowledge_base.universal_principles:
                principle = self.knowledge_base.universal_principles[principle_type]
                response = {
                    "principle_type": principle_type,
                    "principle": principle["principle"],
                    "rationale": principle["rationale"],
                    "application": principle["application"],
                }
            else:
                raise ValueError(f"Unknown principle type: {principle_type}")
        else:
            response = {
                "universal_principles": self.knowledge_base.universal_principles,
                "description": "These principles apply to all content types and ensure consistent quality standards",
            }

        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(response, indent=2))]
        )

    async def _get_testing_strategy(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Get testing strategy recommendations for any content type."""
        content_type = arguments.get("content_type")
        complexity = arguments.get("complexity", "medium")

        response = {
            "content_type": content_type,
            "complexity": complexity,
            "test_pyramid": self.knowledge_base.testing_strategies["test_pyramid"],
            "universal_testing_principle": self.knowledge_base.testing_strategies[
                "universal_testing_principle"
            ],
            "recommendations": [],
        }

        # Add content-type specific recommendations
        if content_type == "code":
            response["recommendations"].extend(
                [
                    "Implement unit tests for all functions and methods",
                    "Add integration tests for external system interactions",
                    "Include security testing for authentication and authorization",
                    "Perform static analysis for code quality and security",
                ]
            )
        elif content_type == "documentation":
            response["recommendations"].extend(
                [
                    "Validate all links and references",
                    "Test all code examples and commands",
                    "Review for accuracy and completeness",
                    "Check readability and clarity",
                ]
            )
        elif content_type == "diagram":
            response["recommendations"].extend(
                [
                    "Validate diagram syntax and rendering",
                    "Review for accuracy and completeness",
                    "Test with different data sets (for data visualizations)",
                    "Ensure accessibility and clarity",
                ]
            )
        elif content_type == "ui_component":
            response["recommendations"].extend(
                [
                    "Test component behavior and props",
                    "Validate accessibility requirements",
                    "Test integration with other components",
                    "Perform visual regression testing",
                ]
            )
        elif content_type == "configuration":
            response["recommendations"].extend(
                [
                    "Validate syntax and structure",
                    "Test with different environments",
                    "Perform security scanning",
                    "Validate against best practices",
                ]
            )

        # Adjust recommendations based on complexity
        if complexity == "simple":
            response["recommendations"] = response["recommendations"][
                :2
            ]  # Focus on basics
        elif complexity == "complex":
            response["recommendations"].extend(
                [
                    "Implement comprehensive test coverage",
                    "Add performance testing",
                    "Include stress testing",
                    "Perform thorough security analysis",
                ]
            )

        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(response, indent=2))]
        )


async def main():
    """Main entry point for the MCP server."""
    server = UniversalCompletenessMCPServer()

    # Create stdio server
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="universal-cicd-pipeline-testing-completeness-server",
                server_version="1.0.0",
                capabilities=server.server.get_capabilities(
                    notification_options=NotificationOptions(tools_changed=False),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())
