[CmdletBinding()]
param(
    [switch]$Project,
    [string]$TargetDir = (Get-Location).Path,
    [ValidateSet("auto", "claude", "codex", "antigravity", "all")]
    [string]$Agent = "auto",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillSrc = Join-Path $ScriptDir "skills\betterseo"
$ClaudeCmdSrc = Join-Path $ScriptDir "adapters\claude\commands\betterseo.md"

if (-not (Test-Path $SkillSrc)) {
    throw "Could not find skills\betterseo at $SkillSrc. Run install.ps1 from the cloned repository root."
}

function Copy-Skill {
    param([string]$Dest, [string]$Label)
    if ($DryRun) {
        Write-Host "[dry-run] Would install $Label -> $Dest"
        return
    }
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Copy-Item -Path (Join-Path $SkillSrc "*") -Destination $Dest -Recurse -Force
    Write-Host "Installed $Label -> $Dest"
}

function Copy-ClaudeCmd {
    param([string]$Dest)
    if (-not (Test-Path $ClaudeCmdSrc)) { return }
    if ($DryRun) {
        Write-Host "[dry-run] Would install Claude command -> $Dest\betterseo.md"
        return
    }
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Copy-Item -Path $ClaudeCmdSrc -Destination (Join-Path $Dest "betterseo.md") -Force
}

$HomeDir = $env:USERPROFILE
$HasClaude = $false
$HasCodex = $false
$HasAgy = $false

if ($Agent -eq "all") {
    $HasClaude = $true; $HasCodex = $true; $HasAgy = $true
} elseif ($Agent -ne "auto") {
    switch ($Agent) {
        "claude" { $HasClaude = $true }
        "codex" { $HasCodex = $true }
        "antigravity" { $HasAgy = $true }
    }
} else {
    if ((Get-Command claude -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $HomeDir ".claude"))) { $HasClaude = $true }
    if ((Get-Command codex -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $HomeDir ".codex"))) { $HasCodex = $true }
    if ((Get-Command agy -ErrorAction SilentlyContinue) -or (Test-Path (Join-Path $HomeDir ".gemini"))) { $HasAgy = $true }
}

if (-not ($HasClaude -or $HasCodex -or $HasAgy)) {
    Write-Host "No specific agent CLI/config detected; installing to cross-agent .agents\skills\betterseo"
    if ($Project) {
        Copy-Skill (Join-Path $TargetDir ".agents\skills\betterseo") "Cross-Agent (project)"
    } else {
        Copy-Skill (Join-Path $HomeDir ".agents\skills\betterseo") "Cross-Agent (global)"
    }
    exit 0
}

if ($Project) {
    if ($HasClaude) {
        Copy-Skill (Join-Path $TargetDir ".claude\skills\betterseo") "Claude Code (project)"
        Copy-ClaudeCmd (Join-Path $TargetDir ".claude\commands")
    }
    if ($HasCodex) {
        Copy-Skill (Join-Path $TargetDir ".codex\skills\betterseo") "Codex CLI (project)"
    }
    if ($HasAgy) {
        Copy-Skill (Join-Path $TargetDir ".agents\skills\betterseo") "Antigravity / Cross-Agent (project)"
    }
} else {
    if ($HasClaude) {
        Copy-Skill (Join-Path $HomeDir ".claude\skills\betterseo") "Claude Code (global)"
        Copy-ClaudeCmd (Join-Path $HomeDir ".claude\commands")
    }
    if ($HasCodex) {
        Copy-Skill (Join-Path $HomeDir ".codex\skills\betterseo") "Codex CLI (global)"
    }
    if ($HasAgy) {
        Copy-Skill (Join-Path $HomeDir ".gemini\config\skills\betterseo") "Google Antigravity (global)"
        Copy-Skill (Join-Path $HomeDir ".agents\skills\betterseo") "Cross-Agent (global)"
    }
}

Write-Host "Done! Trigger the skill in your agent with: /betterseo setup"
