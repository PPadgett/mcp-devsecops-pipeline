Feature: Comprehensive MCP Server Functionality
  As a developer using the CI Advisor MCP Server
  I want to ensure all server functionality works correctly
  So that I can rely on it for CI/CD advisory guidance

  Background:
    Given the MCP server is properly configured
    And the server is running with stdio transport
    And logging is configured appropriately

  # ============================================================================
  # SERVER INITIALIZATION AND LIFECYCLE
  # ============================================================================

  Scenario: Server initialization and startup
    When the server starts up
    Then it should configure logging with the correct level
    And it should log server metadata information
    And it should establish stdio server connection
    And it should be ready to accept client connections

  Scenario: Server graceful shutdown
    When a shutdown signal is received
    Then the server should log shutdown information
    And it should close all connections gracefully
    And it should complete shutdown without errors

  Scenario: Server error handling during startup
    When an error occurs during server startup
    Then the server should log the error with full details
    And it should raise the exception appropriately
    And it should complete shutdown cleanup

  # ============================================================================
  # TOOLS FUNCTIONALITY
  # ============================================================================

  Scenario: List tools endpoint
    When a client requests to list available tools
    Then the server should return an empty tools list
    And it should log the list_tools call at debug level
    And the response should indicate this is an advisory-only server

  Scenario: Call tool with health check
    When a client calls the "health_check" tool
    Then the server should return a health status message
    And the response should include server name and version
    And it should log the tool call at debug level

  Scenario: Call tool with unknown tool name
    When a client calls an unknown tool
    Then the server should return an advisory message
    And the response should direct to the ci-advisory resource
    And it should log the tool call at debug level
    And the response should explain this is an advisory-only server

  Scenario: Call tool with various arguments
    When a client calls a tool with different argument types
    Then the server should handle all argument types gracefully
    And it should log the arguments at debug level
    And it should return appropriate advisory response

  # ============================================================================
  # RESOURCES FUNCTIONALITY
  # ============================================================================

  Scenario: List resources endpoint
    When a client requests to list available resources
    Then the server should return the ci-advisory resource
    And the resource should have the correct URI "mem://ci-advisory"
    And the resource should have MIME type "text/markdown"
    And the resource should have appropriate name and description
    And it should log the list_resources call at debug level

  Scenario: Read existing resource
    When a client requests to read "mem://ci-advisory"
    Then the server should return the advisory content in markdown format
    And the content should include CI/CD best practices guidance
    And the content should mention Gitleaks and syntax checks
    And it should log the read_resource call at debug level

  Scenario: Read unknown resource
    When a client requests to read an unknown resource URI
    Then the server should return "Unknown resource URI" message
    And it should log a warning for the unknown URI
    And it should log the read_resource call at debug level

  Scenario: Read resource with invalid URI
    When a client requests to read a resource with invalid URI format
    Then the server should handle the request gracefully
    And it should return appropriate error message
    And it should log the request appropriately

  # ============================================================================
  # PROMPTS FUNCTIONALITY
  # ============================================================================

  Scenario: List prompts endpoint
    When a client requests to list available prompts
    Then the server should return the ci-advisory prompt
    And the prompt should have the name "ci-advisory"
    And the prompt should have appropriate description
    And the prompt should have no arguments (None)
    And it should log the list_prompts call at debug level

  Scenario: Get existing prompt
    When a client requests to get the "ci-advisory" prompt
    Then the server should return the prompt with advisory content
    And the prompt should have assistant role messages
    And the content should include CI/CD best practices
    And it should log the get_prompt call at debug level

  Scenario: Get unknown prompt
    When a client requests to get an unknown prompt name
    Then the server should return a helpful error message
    And the message should mention available prompts
    And it should log a warning for the unknown prompt
    And it should log the get_prompt call at debug level

  Scenario: Get prompt with invalid input
    When a client requests to get a prompt with invalid name
    Then the server should validate the input properly
    And it should return "Invalid prompt name" message
    And it should log a warning for invalid input
    And it should list available prompts in the response

  Scenario: Get prompt with empty or null name
    When a client requests to get a prompt with empty name
    Then the server should handle the empty input gracefully
    And it should return appropriate validation error
    And it should log the validation failure

  # ============================================================================
  # LOGGING FUNCTIONALITY
  # ============================================================================

  Scenario: Debug logging configuration
    When the server is configured with DEBUG log level
    Then it should enable debug logging for MCP components
    And it should set debug level for noisy loggers
    And it should log debug messages appropriately

  Scenario: File logging configuration
    When file logging is enabled
    Then it should create a log file handler
    And it should use UTF-8 encoding
    And it should use appropriate log format
    And it should log file logging status

  Scenario: File logging failure handling
    When file logging fails to initialize
    Then the server should log a warning message
    And it should continue operation without file logging
    And it should not crash the server

  Scenario: Environment variable log level configuration
    When MCP_LOG_LEVEL environment variable is set
    Then the server should use the specified log level
    And it should handle invalid log levels gracefully
    And it should default to INFO level if needed

  Scenario: Debug mode environment variable
    When MCP_DEBUG environment variable is set to "1"
    Then the server should enable debug mode
    And it should set log level to DEBUG
    And it should enable file logging if not specified

  # ============================================================================
  # ERROR HANDLING AND RESILIENCE
  # ============================================================================

  Scenario: Invalid tool call handling
    When a client makes an invalid tool call
    Then the server should handle the error gracefully
    And it should return appropriate error response
    And it should log the error appropriately
    And it should not crash the server

  Scenario: Invalid resource request handling
    When a client makes an invalid resource request
    Then the server should handle the error gracefully
    And it should return appropriate error response
    And it should log the error appropriately
    And it should not crash the server

  Scenario: Invalid prompt request handling
    When a client makes an invalid prompt request
    Then the server should handle the error gracefully
    And it should return appropriate error response
    And it should log the error appropriately
    And it should not crash the server

  Scenario: Network or connection errors
    When a network or connection error occurs
    Then the server should handle the error gracefully
    And it should log the error with full details
    And it should attempt graceful shutdown
    And it should not leave resources in an inconsistent state

  # ============================================================================
  # ADVISORY CONTENT VALIDATION
  # ============================================================================

  Scenario: Advisory content structure
    Given the advisory content is retrieved
    When the content is examined
    Then it should be in markdown format
    And it should mention Gitleaks for secret scanning
    And it should mention parse-only syntax checks
    And it should emphasize fail-fast principles
    And it should mention language-appropriate parsing
    And it should clarify the advisory-only nature

  Scenario: Advisory content completeness
    Given the advisory content is retrieved
    When the content is analyzed
    Then it should cover all CI/CD best practices
    And it should provide clear guidance for developers
    And it should emphasize security-first approach
    And it should mention early failure strategies
    And it should be comprehensive yet concise

  # ============================================================================
  # SERVER METADATA AND CAPABILITIES
  # ============================================================================

  Scenario: Server metadata validation
    Given the server is running
    When the server metadata is examined
    Then it should have the correct name "CI Advisor MCP Server"
    And it should have version "1.0.0"
    And it should have appropriate description
    And it should indicate tools capability as False
    And it should indicate resources capability as True
    And it should indicate prompts capability as True

  Scenario: Server capabilities alignment
    Given the server capabilities are defined
    When the actual server behavior is tested
    Then the tools endpoint should return empty list
    And the resources endpoint should return advisory resource
    And the prompts endpoint should return advisory prompt
    And the behavior should match the declared capabilities

  # ============================================================================
  # PERFORMANCE AND CONCURRENCY
  # ============================================================================

  Scenario: Concurrent request handling
    When multiple clients make concurrent requests
    Then the server should handle all requests correctly
    And it should maintain proper response isolation
    And it should not mix up responses between clients
    And it should log all requests appropriately

  Scenario: Request performance
    When a client makes a request
    Then the server should respond within reasonable time
    And the response should be consistent
    And the logging should not impact performance significantly
    And the server should remain responsive

  # ============================================================================
  # SECURITY AND SAFETY
  # ============================================================================

  Scenario: Advisory-only nature enforcement
    Given the server is advisory-only by design
    When any tool is called
    Then the server should not execute any external code
    And it should not generate or modify files
    And it should not make network requests
    And it should only return guidance text

  Scenario: Input sanitization
    When malicious or malformed input is provided
    Then the server should handle it safely
    And it should not execute any dangerous operations
    And it should return appropriate error messages
    And it should log the suspicious input

  Scenario: Resource isolation
    Given the server runs in its own process
    When the server processes requests
    Then it should not access unauthorized system resources
    And it should not modify system configuration
    And it should maintain proper isolation
