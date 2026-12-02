<#
.SYNOPSIS
  Install ITBA Agent Skills (EN or VI) into Antigravity, Claude Code, Cursor,
  GitHub Copilot, OpenAI Codex, or Windsurf on Windows PowerShell.

.EXAMPLE
  .\scripts\install.ps1 -Lang vi -Target claude -Global
.EXAMPLE
  .\scripts\install.ps1 -Lang en -Target cursor -Workspace C:\Projects\MyApp -Skill ba-erd-data-model,ba-brd-writer
.EXAMPLE
  .\scripts\install.ps1 -Lang vi -List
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

    [switch]$List
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Split-Path -Parent $ScriptDir
$SrcSkills = Join-Path (Join-Path $RepoRoot "skills") $Lang

if (-not (Test-Path $SrcSkills)) {
    throw "Skills directory not found: $SrcSkills"
}

if ($List) {
    Write-Host "Available ITBA Agent Skills ($Lang):"
    Get-ChildItem -Path $SrcSkills -Directory | Sort-Object Name | ForEach-Object {
        if (Test-Path (Join-Path $_.FullName "SKILL.md")) {
            Write-Host "  - $($_.Name)"
        }
    }
    exit 0
}

if (-not $Global -and [string]::IsNullOrWhiteSpace($Workspace)) {
    throw "Specify either -Global or -Workspace <path> (or use -List)."
}

function Resolve-Destination {
    param([string]$TargetName)

    if ($Global) {
        $homeDir = $env:USERPROFILE
        if ([string]::IsNullOrWhiteSpace($homeDir)) { $homeDir = $HOME }
        switch ($TargetName) {
            "antigravity" { return Join-Path $homeDir ".gemini\config\skills" }
            "claude"      { return Join-Path $homeDir ".claude\skills" }
            "cursor"      { return Join-Path $homeDir ".cursor\skills" }
            "copilot"     { return Join-Path $homeDir ".copilot\skills" }
            "codex"       { return Join-Path $homeDir ".codex\skills" }
            "windsurf"    { return Join-Path $homeDir ".codeium\windsurf\skills" }
            default       { throw "Unknown target: $TargetName" }
        }
    } else {
        switch ($TargetName) {
            "antigravity" { return Join-Path $Workspace ".agents\skills" }
            "claude"      { return Join-Path $Workspace ".claude\skills" }
            "cursor"      { return Join-Path $Workspace ".cursor\skills" }
            "copilot"     { return Join-Path $Workspace ".github\skills" }
            "codex"       { return Join-Path $Workspace ".codex\skills" }
            "windsurf"    { return Join-Path $Workspace ".windsurf\skills" }
            default       { throw "Unknown target: $TargetName" }
        }
    }
}

$SelectedPaths = @()
if (-not [string]::IsNullOrWhiteSpace($Skill)) {
    foreach ($raw in $Skill.Split(",")) {
        $name = $raw.Trim()
        if ([string]::IsNullOrWhiteSpace($name)) { continue }
        $cand = Join-Path $SrcSkills $name
        if (-not (Test-Path (Join-Path $cand "SKILL.md"))) {
            throw "Skill '$name' not found in $SrcSkills (run with -List to inspect available skills)."
        }
        $SelectedPaths += $cand
    }
} else {
    $SelectedPaths = Get-ChildItem -Path $SrcSkills -Directory |
        Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } |
        Sort-Object Name |
        ForEach-Object { $_.FullName }
}

$Targets = if ($Target -eq "all") {
    @("antigravity", "claude", "cursor", "copilot", "codex", "windsurf")
} else {
    @($Target)
}

foreach ($t in $Targets) {
    $dest = Resolve-Destination -TargetName $t
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    $count = 0
    foreach ($skillPath in $SelectedPaths) {
        $skillName = Split-Path -Leaf $skillPath
        $targetPath = Join-Path $dest $skillName
        if (Test-Path $targetPath) {
            Remove-Item -Recurse -Force $targetPath
        }
        Copy-Item -Recurse -Force $skillPath $targetPath
        $count++
    }
    Write-Host "Installed [$Lang -> $t]: $count skill(s) -> $dest"
}
