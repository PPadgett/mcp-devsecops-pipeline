# MCP Server Startup Script
# This script starts the Universal Completeness MCP Server

param(
    [switch]$InstallDependencies,
    [switch]$Verbose,
    [string]$PythonPath = "python"
)

# Set error action preference
$ErrorActionPreference = "Stop"

# Colors for output
$Green = "Green"
$Red = "Red"
$Yellow = "Yellow"
$Cyan = "Cyan"

function Write-Status {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] $Message" -ForegroundColor $Color
}

function Test-PythonInstallation {
    Write-Status "Checking Python installation..." $Cyan
    
    try {
        $pythonVersion = & $PythonPath --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Status "✓ Python found: $pythonVersion" $Green
            return $true
        } else {
            Write-Status "✗ Python not found or not accessible" $Red
            return $false
        }
    } catch {
        Write-Status "✗ Error checking Python: $($_.Exception.Message)" $Red
        return $false
    }
}

function Install-Dependencies {
    Write-Status "Installing Python dependencies..." $Cyan
    
    if (Test-Path "requirements.txt") {
        try {
            Write-Status "Running: pip install -r requirements.txt" $Yellow
            & pip install -r requirements.txt
            if ($LASTEXITCODE -eq 0) {
                Write-Status "✓ Dependencies installed successfully" $Green
                return $true
            } else {
                Write-Status "✗ Failed to install dependencies" $Red
                return $false
            }
        } catch {
            Write-Status "✗ Error installing dependencies: $($_.Exception.Message)" $Red
            return $false
        }
    } else {
        Write-Status "✗ requirements.txt not found" $Red
        return $false
    }
}

function Test-MCPServerFiles {
    Write-Status "Checking MCP server files..." $Cyan
    
    $requiredFiles = @("mcp_server.py", "requirements.txt", "mcp-server-config.yaml")
    $missingFiles = @()
    
    foreach ($file in $requiredFiles) {
        if (Test-Path $file) {
            Write-Status "✓ Found: $file" $Green
        } else {
            Write-Status "✗ Missing: $file" $Red
            $missingFiles += $file
        }
    }
    
    return $missingFiles.Count -eq 0
}

function Start-MCPServer {
    Write-Status "Starting MCP Server..." $Cyan
    Write-Status "Server will provide Universal CI/CD Pipeline Testing Completeness knowledge base" $Yellow
    Write-Status "Server will run in background - use stop-mcp-server.ps1 to stop it" $Yellow
    Write-Host ""
    
    try {
        # Start the MCP server as a background process
        $process = Start-Process -FilePath $PythonPath -ArgumentList "mcp_server.py" -PassThru -WindowStyle Hidden
        
        # Store the process ID in a file for the stop script to use
        $process.Id | Out-File -FilePath "mcp-server-process.txt" -Encoding UTF8
        
        Write-Status "MCP Server started successfully in background (Process ID: $($process.Id))" $Green
        Write-Status "Server is now running and ready to accept connections" $Green
        Write-Status "Use 'Get-Process -Id $($process.Id)' to check status or './stop-mcp-server.ps1' to stop the server" $Yellow
        Write-Host ""
        
        # Show process status
        Get-Process -Id $process.Id | Select-Object Id, ProcessName, CPU, WorkingSet | Format-Table -AutoSize
        
        return $true
    } catch {
        Write-Status "✗ Error starting MCP server: $($_.Exception.Message)" $Red
        return $false
    }
}

function Show-Usage {
    Write-Host @"
MCP Server Startup Script

Usage:
    .\start-mcp-server.ps1 [Options]

Options:
    -InstallDependencies    Install Python dependencies before starting
    -Verbose               Show detailed output
    -PythonPath <path>     Specify Python executable path (default: python)

Examples:
    .\start-mcp-server.ps1
    .\start-mcp-server.ps1 -InstallDependencies
    .\start-mcp-server.ps1 -PythonPath "python3" -Verbose

"@ -ForegroundColor $Cyan
}

# Main execution
function Main {
    Write-Host "=" * 60 -ForegroundColor $Cyan
    Write-Host "Universal CI/CD Pipeline Testing Completeness MCP Server" -ForegroundColor $Cyan
    Write-Host "=" * 60 -ForegroundColor $Cyan
    Write-Host ""
    
    # Check if help is requested
    if ($args -contains "-h" -or $args -contains "--help" -or $args -contains "-?") {
        Show-Usage
        return
    }
    
    # Step 1: Check Python installation
    if (-not (Test-PythonInstallation)) {
        Write-Status "Please install Python and ensure it's in your PATH" $Red
        Write-Status "Download from: https://www.python.org/downloads/" $Yellow
        return
    }
    
    # Step 2: Check MCP server files
    if (-not (Test-MCPServerFiles)) {
        Write-Status "Missing required files. Please ensure all MCP server files are present." $Red
        return
    }
    
    # Step 3: Install dependencies if requested
    if ($InstallDependencies) {
        if (-not (Install-Dependencies)) {
            Write-Status "Failed to install dependencies. Please check your internet connection and try again." $Red
            return
        }
    }
    
    # Step 4: Start the MCP server
    Write-Host ""
    Write-Status "Ready to start MCP server..." $Green
    Write-Status "The server will provide CI/CD pipeline testing tools for:" $Yellow
    Write-Status "  • get_completeness_requirements - Get pipeline testing requirements" $Yellow
    Write-Status "  • validate_content_completeness - Validate pipeline testing criteria" $Yellow
    Write-Status "  • get_universal_principles - Get CI/CD pipeline principles" $Yellow
    Write-Status "  • get_testing_strategy - Get pipeline testing strategies" $Yellow
    Write-Host ""
    
    Start-MCPServer
}

# Run the main function
Main
