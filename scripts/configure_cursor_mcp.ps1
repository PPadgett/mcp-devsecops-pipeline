#!/usr/bin/env pwsh
[CmdletBinding()]
param(
    [string]$WorkspacePath = (Resolve-Path .).Path,
    [string]$PythonCommand = 'python',
    [string]$ServerScript = 'mcp_server.py',
    [string]$LogLevel = 'DEBUG',
    [switch]$DebugLogging,
    [string]$LogFile,
    [switch]$NoBackup,
    [switch]$Absolute,
    [switch]$WriteProjectFile
)

$ErrorActionPreference = 'Stop'

if (-not $PSBoundParameters.ContainsKey('DebugLogging')) { $DebugLogging = $true }
if (-not $PSBoundParameters.ContainsKey('WriteProjectFile')) { $WriteProjectFile = $true }
if (-not $PSBoundParameters.ContainsKey('LogFile') -or [string]::IsNullOrWhiteSpace($LogFile)) {
    $LogFile = Join-Path $WorkspacePath 'mcp.log'
}

if (-not (Test-Path $WorkspacePath)) {
    throw "WorkspacePath not found: $WorkspacePath"
}

$cursorConfigPath = Join-Path $WorkspacePath 'cursor_mcp.json'
$projectDir = Join-Path $WorkspacePath '.cursor'
$projectConfigPath = Join-Path $projectDir 'mcp.json'

# Ensure scripts directory is the working directory for relative paths
Push-Location $WorkspacePath
try {
    if (-not (Test-Path $ServerScript)) {
        throw "Server script not found at: $(Join-Path $WorkspacePath $ServerScript)"
    }

    # Validate python availability
    $pyExec = $null
    try {
        $pyVersion = & $PythonCommand -c "import sys; print(sys.version); print(sys.executable)" 2>$null
        $pyLines = $pyVersion -split "`n"
        $pyVer = $pyLines[0]
        $pyExec = if ($pyLines.Length -ge 2) { $pyLines[1].Trim() } else { $PythonCommand }
    } catch {
        throw "Python command '$PythonCommand' not found or not runnable."
    }

    # Build env map
    $envMap = [ordered]@{
        PYTHONPATH       = '.'
        PYTHONUNBUFFERED = '1'
        PYTHONIOENCODING = 'utf-8'
        PYTHONUTF8       = '1'
        MCP_LOG_LEVEL    = $LogLevel
        MCP_DEBUG        = ($(if ($DebugLogging) { '1' } else { '0' }))
        MCP_LOG_FILE     = $LogFile
    }

    $serverScriptPath = if ($Absolute) { (Resolve-Path (Join-Path $WorkspacePath $ServerScript)).Path } else { $ServerScript }
    $commandValue = if ($Absolute -and $pyExec) { $pyExec } else { $PythonCommand }

    $serverDef = [ordered]@{
        command = $commandValue
        args    = @($serverScriptPath)
        env     = $envMap
        cwd     = $WorkspacePath
    }

    $rootObj = [ordered]@{
        mcpServers = @{ 'ci-advisor-mcp' = $serverDef }
        experimental = @{ mcp = $true }
        'cursor.experimental.mcp' = $true
    }

    $json = $rootObj | ConvertTo-Json -Depth 8

    if ((Test-Path $cursorConfigPath) -and -not $NoBackup) {
        $timestamp = Get-Date -Format 'yyyyMMdd-HHmmss'
        $backupPath = "$cursorConfigPath.$timestamp.bak"
        Copy-Item $cursorConfigPath $backupPath -Force
    }

    Set-Content -Path $cursorConfigPath -Value ($json + "`n") -Encoding UTF8

    Write-Host "Wrote: $cursorConfigPath" -ForegroundColor Green
    if ($WriteProjectFile) {
        if (-not (Test-Path $projectDir)) { New-Item -ItemType Directory -Path $projectDir | Out-Null }
        if ((Test-Path $projectConfigPath) -and -not $NoBackup) {
            $timestamp = Get-Date -Format 'yyyyMMdd-HHmmss'
            Copy-Item $projectConfigPath "$projectConfigPath.$timestamp.bak" -Force
        }
        Set-Content -Path $projectConfigPath -Value ($json + "`n") -Encoding UTF8
        Write-Host "Wrote: $projectConfigPath" -ForegroundColor Green
    }
    Write-Host "Python: $commandValue ($pyVer)" -ForegroundColor DarkGray
    Write-Host "Log file: $LogFile" -ForegroundColor DarkGray
    Write-Host "Debug: $($DebugLogging.IsPresent) | Level: $LogLevel" -ForegroundColor DarkGray
    if ($Absolute) {
        Write-Host "Using absolute paths. Script: $serverScriptPath" -ForegroundColor DarkGray
    }
}
finally {
    Pop-Location
}


