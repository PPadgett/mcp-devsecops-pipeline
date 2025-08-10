#!/usr/bin/env pwsh
[CmdletBinding()]
param(
    [string]$RepoRoot = (Split-Path $PSScriptRoot -Parent),
    [string]$PythonExe = 'python',
    [string]$ServerScript = 'mcp_server.py',
    [string]$LogFile = '',
    [int]$Seconds = 3
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path $RepoRoot)) { throw "RepoRoot not found: $RepoRoot" }
if ([string]::IsNullOrWhiteSpace($LogFile)) {
    $LogFile = Join-Path $RepoRoot 'mcp.log'
}

Push-Location $RepoRoot
try {
    $serverPath = if ([System.IO.Path]::IsPathRooted($ServerScript)) { $ServerScript } else { Join-Path $RepoRoot $ServerScript }
    if (-not (Test-Path $serverPath)) { throw "Server script not found: $serverPath" }

    $env:PYTHONPATH = '.'
    $env:PYTHONUNBUFFERED = '1'
    $env:PYTHONIOENCODING = 'utf-8'
    $env:PYTHONUTF8 = '1'
    $env:PYTHONASYNCIODEBUG = '1'
    $env:ANYIO_DEBUG = '1'
    $env:MCP_LOG_LEVEL = 'DEBUG'
    $env:MCP_DEBUG = '1'
    $env:MCP_LOG_FILE = $LogFile

    if (Test-Path $LogFile) { Remove-Item -Force $LogFile }

    $stderrPath = Join-Path $RepoRoot 'mcp_stderr.txt'
    $stdoutPath = Join-Path $RepoRoot 'mcp_stdout.txt'
    if (Test-Path $stderrPath) { Remove-Item -Force $stderrPath }
    if (Test-Path $stdoutPath) { Remove-Item -Force $stdoutPath }

    $proc = Start-Process -FilePath $PythonExe `
        -ArgumentList $serverPath `
        -WorkingDirectory $RepoRoot `
        -PassThru `
        -NoNewWindow `
        -RedirectStandardError $stderrPath `
        -RedirectStandardOutput $stdoutPath

    Wait-Process -Id $proc.Id -Timeout $Seconds -ErrorAction SilentlyContinue
    if (-not $proc.HasExited) {
        try { Stop-Process -Id $proc.Id -Force } catch { }
    }

    if (Test-Path $LogFile) {
        Get-Content $LogFile -Tail 100 | Write-Output
        if (Test-Path $stderrPath) { "--- STDERR ---"; Get-Content $stderrPath -Tail 200 | Write-Output }
        if (Test-Path $stdoutPath) { "--- STDOUT ---"; Get-Content $stdoutPath -Tail 200 | Write-Output }
        exit 0
    } else {
        Write-Output "NO_LOG_FILE: $LogFile"
        if (Test-Path $stderrPath) { "--- STDERR ---"; Get-Content $stderrPath -Tail 200 | Write-Output }
        if (Test-Path $stdoutPath) { "--- STDOUT ---"; Get-Content $stdoutPath -Tail 200 | Write-Output }
        exit 2
    }
}
finally {
    Pop-Location
}


