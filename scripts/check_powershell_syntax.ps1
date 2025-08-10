$ErrorActionPreference = 'Stop'

# Fast PowerShell syntax checker: parses all .ps1 files and fails on first error
function Test-PSSyntaxFast {
  param(
    [string]$Root = (Get-Location).Path
  )

  $excluded = @('.git', '.github', '.venv', 'venv', '.pytest_cache', 'htmlcov', '__pycache__')

  $errors = @()
  Get-ChildItem -Path $Root -Recurse -Filter *.ps1 -File | Where-Object {
    $dir = Split-Path $_.FullName -Parent | Split-Path -Leaf
    $excluded -notcontains $dir
  } | ForEach-Object {
    try {
      [void][System.Management.Automation.Language.Parser]::ParseFile($_.FullName, [ref]$null, [ref]$null)
    } catch {
      $errors += "$_"
    }
  }

  if ($errors.Count -gt 0) {
    Write-Host "PowerShell syntax errors detected:" -ForegroundColor Red
    $errors | ForEach-Object { Write-Host " - $_" -ForegroundColor Red }
    exit 1
  }

  Write-Host "PowerShell syntax OK" -ForegroundColor Green
}

Test-PSSyntaxFast -Root (Resolve-Path .)


