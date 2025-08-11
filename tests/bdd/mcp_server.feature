Feature: MCP Server Functionality
  As a developer
  I want to ensure the MCP server works correctly
  So that it can provide reliable Model Context Protocol services

  Background:
    Given the MCP server is running
    And the server is properly configured

  Scenario: Server initialization
    When the server starts up
    Then it should load all required modules
    And it should establish proper logging
    And it should be ready to accept connections

  Scenario: Tool execution
    Given a valid tool request is received
    When the tool is executed
    Then it should return appropriate results
    And it should handle errors gracefully

  Scenario: Logging functionality
    Given various log levels are triggered
    When messages are logged
    Then they should be written to the correct output
