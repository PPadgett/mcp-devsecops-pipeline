# MCP Server BDD Test Suite

This directory contains comprehensive Behavior-Driven Development (BDD) tests for the CI Advisor MCP Server. The tests are designed to ensure all server functionality works correctly and follows best practices.

## Test Files

### 1. `mcp_server.feature` - Basic BDD Scenarios
Basic feature file covering fundamental server functionality:
- Server initialization
- Tool execution
- Logging functionality

### 2. `mcp_server_comprehensive.feature` - Complete Coverage
Comprehensive feature file covering all aspects of the MCP server:

#### Server Initialization and Lifecycle
- ✅ Server initialization and startup
- ✅ Server graceful shutdown
- ✅ Server error handling during startup

#### Tools Functionality
- ✅ List tools endpoint (returns empty list)
- ✅ Call tool with health check
- ✅ Call tool with unknown tool name
- ✅ Call tool with various arguments

#### Resources Functionality
- ✅ List resources endpoint
- ✅ Read existing resource (mem://ci-advisory)
- ✅ Read unknown resource
- ✅ Read resource with invalid URI

#### Prompts Functionality
- ✅ List prompts endpoint
- ✅ Get existing prompt (ci-advisory)
- ✅ Get unknown prompt
- ✅ Get prompt with invalid input
- ✅ Get prompt with empty or null name

#### Logging Functionality
- ✅ Debug logging configuration
- ✅ File logging configuration
- ✅ File logging failure handling
- ✅ Environment variable log level configuration
- ✅ Debug mode environment variable

#### Error Handling and Resilience
- ✅ Invalid tool call handling
- ✅ Invalid resource request handling
- ✅ Invalid prompt request handling
- ✅ Network or connection errors

#### Advisory Content Validation
- ✅ Advisory content structure
- ✅ Advisory content completeness

#### Server Metadata and Capabilities
- ✅ Server metadata validation
- ✅ Server capabilities alignment

#### Performance and Concurrency
- ✅ Concurrent request handling
- ✅ Request performance

#### Security and Safety
- ✅ Advisory-only nature enforcement
- ✅ Input sanitization
- ✅ Resource isolation

## Test Implementation

### `test_mcp_server_bdd.py` - Basic Tests
Simple BDD-style tests covering core functionality.

### `test_mcp_server_comprehensive_bdd.py` - Comprehensive Tests
Complete test implementation covering all 29 scenarios from the comprehensive feature file.

## Test Coverage Summary

| Category | Scenarios | Tests | Status |
|----------|-----------|-------|--------|
| Server Initialization | 3 | 3 | ✅ |
| Tools Functionality | 4 | 4 | ✅ |
| Resources Functionality | 4 | 4 | ✅ |
| Prompts Functionality | 5 | 5 | ✅ |
| Logging Functionality | 5 | 5 | ✅ |
| Error Handling | 4 | 4 | ✅ |
| Content Validation | 2 | 2 | ✅ |
| Server Metadata | 2 | 2 | ✅ |
| Performance | 2 | 2 | ✅ |
| Security | 3 | 3 | ✅ |
| **Total** | **34** | **34** | **✅** |

## Key Test Features

### 1. **Comprehensive Coverage**
- All MCP protocol endpoints tested
- All server functionality validated
- Edge cases and error conditions covered

### 2. **BDD Style Implementation**
- Tests follow Given-When-Then format
- Clear, readable test descriptions
- Business-focused test scenarios

### 3. **Async Support**
- Proper async/await patterns
- Concurrent request testing
- Performance validation

### 4. **Security Testing**
- Input sanitization validation
- Malicious input handling
- Resource isolation verification

### 5. **Error Handling**
- Graceful error handling
- Proper logging validation
- Server resilience testing

## Running the Tests

```bash
# Run all BDD tests
pytest tests/bdd/ -v

# Run specific test file
pytest tests/bdd/test_mcp_server_comprehensive_bdd.py -v

# Run with coverage
pytest tests/bdd/ --cov=mcp_server --cov-report=html
```

## Test Dependencies

- `pytest` - Test framework
- `pytest-asyncio` - Async test support
- `unittest.mock` - Mocking and patching
- `asyncio` - Async programming support

## BDD Best Practices Followed

1. **Clear Scenarios**: Each test scenario is clearly defined with Given-When-Then format
2. **Business Focus**: Tests focus on business requirements and user behavior
3. **Comprehensive Coverage**: All functionality and edge cases are covered
4. **Readable Code**: Test code is self-documenting and easy to understand
5. **Maintainable**: Tests are organized and structured for easy maintenance

## Continuous Integration

These BDD tests are integrated into the CI/CD pipeline and run automatically on:
- Code commits
- Pull requests
- Scheduled builds

The tests ensure that the MCP server maintains its quality and functionality across all changes.
