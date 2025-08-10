# Stop MCP Server Script
# This script stops the MCP server that was started in the background

param(
    [switch]$Force,
    [switch]$Verbose
)

# Color definitions
$Red = "Red"
$Green = "Green"
$Yellow = "Yellow"
$Cyan = "Cyan"

# Function to write status messages
function Write-Status {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] $Message" -ForegroundColor $Color
}

function Stop-MCPServer {
    Write-Status "Looking for running MCP server..." $Cyan
    
    # Check if process ID file exists
    if (-not (Test-Path "mcp-server-process.txt")) {
        Write-Status "No MCP server process ID file found. Checking for any Python MCP server processes..." $Yellow
        
        # Look for any Python processes running mcp_server.py
        $mcpProcesses = Get-Process -Name "python" -ErrorAction SilentlyContinue | Where-Object {
            $_.ProcessName -eq "python" -and 
            (Get-WmiObject -Class Win32_Process -Filter "ProcessId = $($_.Id)").CommandLine -like "*mcp_server.py*"
        }
        
        if ($mcpProcesses) {
            Write-Status "Found $($mcpProcesses.Count) MCP server process(es)" $Yellow
            foreach ($process in $mcpProcesses) {
                Write-Status "Stopping process ID: $($process.Id)" $Yellow
                if ($Force) {
                    Stop-Process -Id $process.Id -Force
                    Write-Status "✓ Force stopped process ID: $($process.Id)" $Green
                } else {
                    Stop-Process -Id $process.Id
                    Write-Status "✓ Stopped process ID: $($process.Id)" $Green
                }
            }
            return $true
        } else {
            Write-Status "No MCP server processes found" $Yellow
            return $false
        }
    }
    
    # Read process ID from file
    $processId = Get-Content "mcp-server-process.txt" -ErrorAction SilentlyContinue
    
    if (-not $processId) {
        Write-Status "Process ID file is empty or invalid" $Red
        Remove-Item "mcp-server-process.txt" -ErrorAction SilentlyContinue
        return $false
    }
    
    # Check if process is still running
    $process = Get-Process -Id $processId -ErrorAction SilentlyContinue
    
    if (-not $process) {
        Write-Status "Process ID $processId not found. Process may have already terminated." $Yellow
        Remove-Item "mcp-server-process.txt" -ErrorAction SilentlyContinue
        return $false
    }
    
    Write-Status "Found MCP server process (ID: $processId)" $Yellow
    Write-Status "Process Name: $($process.ProcessName)" $Yellow
    
    Write-Status "Stopping MCP server process..." $Cyan
    
    if ($Force) {
        Stop-Process -Id $processId -Force
        Write-Status "✓ Force stopped MCP server process" $Green
    } else {
        Stop-Process -Id $processId
        Write-Status "✓ Stopped MCP server process" $Green
    }
    
    # Remove the process ID file
    Remove-Item "mcp-server-process.txt" -ErrorAction SilentlyContinue
    Write-Status "✓ Removed process ID file" $Green
    
    return $true
}

function Show-Usage {
    Write-Host @"
MCP Server Stop Script

Usage:
    .\stop-mcp-server.ps1 [Options]

Options:
    -Force               Force stop the server (terminate immediately)
    -Verbose            Show detailed output

Examples:
    .\stop-mcp-server.ps1
    .\stop-mcp-server.ps1 -Force
    .\stop-mcp-server.ps1 -Verbose

"@ -ForegroundColor $Cyan
}

# Main execution
function Main {
    Write-Host "=" * 50 -ForegroundColor $Cyan
    Write-Host "Universal CI/CD Pipeline Testing MCP Server Stop" -ForegroundColor $Cyan
    Write-Host "=" * 50 -ForegroundColor $Cyan
    Write-Host ""
    
    # Check if help is requested
    if ($args -contains "-h" -or $args -contains "--help" -or $args -contains "-?") {
        Show-Usage
        return
    }
    
    # Stop the MCP server
    $stopped = Stop-MCPServer
    
    if ($stopped) {
        Write-Host ""
        Write-Status "✓ MCP server has been stopped successfully" $Green
    } else {
        Write-Host ""
        Write-Status "ℹ No MCP server was running or already stopped" $Yellow
    }
    
    Write-Host ""
    Write-Status "You can use 'Get-Process python' to verify no MCP server processes are running" $Cyan
}

# Run the main function
Main
