# CI Advisor MCP Server

A minimal Model Context Protocol (MCP) server focused on providing CI/CD advisory guidance for code generation workflows. This server is designed to remind developers and AI agents to include essential security and quality checks in their CI pipelines.

## Overview

The CI Advisor MCP Server is an **advisory-only** server that does not generate code, run pipelines, or provide tooling beyond returning guidance text. Its primary purpose is to ensure that whenever code is generated, the responsible party (client/LLM) includes critical CI steps for security scanning and syntax validation.

## Key Features

- **Advisory-Only Design**: Provides guidance without executing or generating CI configurations
- **Security-First Approach**: Emphasizes secret scanning (e.g., Gitleaks) as a critical first step
- **Fast Failure Strategy**: Promotes parse-only syntax checks to fail early before expensive operations
- **MCP Protocol Compliance**: Full implementation of the Model Context Protocol specification
- **Comprehensive Logging**: Configurable logging with file and stderr output support

## Core Principles

The server enforces these CI/CD best practices:

1. **Fail Fast on Syntax Errors**: Perform parse-only checks before any installation, build, or test steps
2. **Security Scanning First**: Always include secret scanning (Gitleaks) as the initial CI step
3. **Language-Appropriate Validation**: Use AST parsing for Python, parser-based checks for PowerShell, etc.
4. **Early Failure Surface**: Keep these critical checks at the beginning of workflows

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd mcp-devsecops-pipeline
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Server

The server runs on stdio and can be started with:

```bash
python mcp_server.py
```

### Environment Variables

- `MCP_LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `MCP_DEBUG`: Set to "1" to enable debug mode and file logging
- `MCP_LOG_FILE`: Specify custom log file path

### Example Usage

```bash
# Run with debug logging
MCP_DEBUG=1 python mcp_server.py

# Run with custom log level
MCP_LOG_LEVEL=WARNING python mcp_server.py
```

## MCP Protocol Endpoints

### Tools
- **list_tools()**: Returns an empty list (advisory-only server)
- **call_tool()**: Returns advisory message directing to resources
  - **health_check**: Special tool for server health verification

### Resources
- **list_resources()**: Returns available advisory resources
- **read_resource()**: Retrieves CI advisory content in Markdown format
  - **mem://ci-advisory**: Main advisory content resource

### Prompts
- **list_prompts()**: Returns available prompt templates
- **get_prompt()**: Retrieves specific prompt content
  - **ci-advisory**: Main advisory prompt template

### Server Features
- **Graceful Shutdown**: Proper handling of interrupt signals
- **Enhanced Logging**: Comprehensive logging with warning levels for unknown requests
- **Input Validation**: Robust validation of all input parameters
- **Error Handling**: Graceful error handling with detailed logging

## Advisory Content

The server provides guidance on including these essential CI steps:

1. **Secret Scanning**: Implement Gitleaks or similar tools to detect secrets in code
2. **Syntax Validation**: Add fast, parse-only checks for target languages
3. **Early Failure**: Position these checks first in the workflow
4. **Language-Specific Parsing**: Use appropriate parsers (AST for Python, etc.)

## Development

### Project Structure

```
mcp-devsecops-pipeline/
├── mcp_server.py          # Main server implementation
├── requirements.txt       # Python dependencies
├── tests/                 # Test suite
│   ├── bdd/              # Behavior-driven development tests
│   └── benchmarks/       # Performance tests
├── .github/workflows/    # CI/CD pipeline definitions
└── scripts/              # Utility scripts
```

### Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=mcp_server

# Run specific test categories
pytest tests/bdd/         # BDD tests
pytest tests/benchmarks/  # Performance tests
```

### Code Quality

The project uses several tools for code quality:

- **Black**: Code formatting
- **Ruff**: Fast Python linter
- **Flake8**: Additional linting
- **Bandit**: Security linting
- **Safety**: Dependency vulnerability scanning

### CI/CD Pipeline

The project includes a comprehensive CI/CD pipeline that:

- Runs unit tests and coverage analysis
- Performs code quality checks (linting, formatting)
- Generates documentation
- Conducts security scanning
- Creates Software Bill of Materials (SBOM)
- Performs dynamic application security testing (DAST)

## Security Considerations

- **Advisory-Only**: The server does not execute code or modify systems
- **No Code Generation**: Does not create CI files or scripts
- **Guidance Focus**: Provides recommendations without implementation
- **Secure Logging**: Configurable logging with proper error handling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions:
- Create an issue in the repository
- Check the logs for debugging information
- Review the MCP protocol documentation

## Related Links

- [Model Context Protocol Specification](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Gitleaks Documentation](https://gitleaks.io/)
- [CI/CD Best Practices](https://docs.github.com/en/actions/guides)
