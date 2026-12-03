<#
.SYNOPSIS
  Zero-clone one-line installer for ITBA Agent Skills on Windows PowerShell.

.DESCRIPTION
  Downloads the ITBA Agent Skills archive from GitHub into a temporary directory,
  invokes scripts/install.ps1 with the forwarded arguments, and cleans up automatically.

.EXAMPLE
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.ps1))) -Lang en -Target antigravity -Global
.EXAMPLE
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.ps1))) -Lang vi -Target claude -Global
.EXAMPLE
  .\scripts\bootstrap.ps1 -Lang ja -List
#>

[CmdletBinding()]
param(
    [ValidateSet("en", "vi", "zh", "ja")]
    [string]$Lang = "en",

    [ValidateSet("antigravity", "claude", "cursor", "copilot", "codex", "windsurf", "all")]
    [string]$Target = "antigravity",

    [switch]$Global,

    [string]$Workspace = "",

    [string]$Skill = "",

    [switch]$List,

    [string]$RepoOwner = $(if ($env:ITBA_REPO_OWNER) { $env:ITBA_REPO_OWNER } else { "Faewon" }),
    [string]$RepoName  = $(if ($env:ITBA_REPO_NAME)  { $env:ITBA_REPO_NAME }  else { "itba-agent-skills" }),
    [string]$RepoRef   = $(if ($env:ITBA_REPO_REF)   { $env:ITBA_REPO_REF }   else { "main" })
)

$ErrorActionPreference = "Stop"

$tmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("itba-agent-skills-" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmpDir -Force | Out-Null

try {
    $zipUrl = "https://github.com/$RepoOwner/$RepoName/archive/refs/heads/$RepoRef.zip"
    $zipPath = Join-Path $tmpDir "repo.zip"
    $extractDir = Join-Path $tmpDir "src"

    Write-Host "Downloading $RepoOwner/$RepoName ($RepoRef)..."
    Invoke-WebRequest -Uri $zipUrl -OutFile $zipPath -UseBasicParsing
    Expand-Archive -Path $zipPath -DestinationPath $extractDir -Force

    $repoRoot = Get-ChildItem -Path $extractDir -Directory | Select-Object -First 1
    if (-not $repoRoot) {
        throw "Failed to locate extracted repository directory."
    }

    $installer = Join-Path (Join-Path $repoRoot.FullName "scripts") "install.ps1"
    if (-not (Test-Path $installer)) {
        throw "Failed to locate scripts\install.ps1 in downloaded archive."
    }

    $installArgs = @{
        Lang   = $Lang
        Target = $Target
    }
    if ($Global) { $installArgs["Global"] = $true }
    if (-not [string]::IsNullOrWhiteSpace($Workspace)) { $installArgs["Workspace"] = $Workspace }
    if (-not [string]::IsNullOrWhiteSpace($Skill)) { $installArgs["Skill"] = $Skill }
    if ($List) { $installArgs["List"] = $true }

    & $installer @installArgs
}
finally {
    if (Test-Path $tmpDir) {
        Remove-Item -Path $tmpDir -Recurse -Force -ErrorAction SilentlyContinue
    }
}
