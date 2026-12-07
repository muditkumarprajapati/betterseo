#!/usr/bin/env node
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawnSync } = require("child_process");

const args = process.argv.slice(2);
const pkgRoot = path.resolve(__dirname, "..");
const skillSrc = path.join(pkgRoot, "skills", "betterseo");
const claudeCmdSrc = path.join(pkgRoot, "adapters", "claude", "commands", "betterseo.md");

function printHelp() {
  console.log(`betterseo v1.0.0 — Cross-agent SEO skill installer & CLI

Usage:
  npx betterseo [install] [--project] [--dir <path>] [--agent auto|claude|codex|antigravity|all] [--dry-run]
  npx betterseo audit [target] [--out SEO-REPORT.md] [--json]
  npx betterseo sitemap <path-or-url> [--verify-urls]

Options:
  -p, --project       Install into current project instead of global agent directories
  -d, --dir <path>    Project directory for --project (default: cwd)
  -a, --agent <name>  Target agent: auto (default), claude, codex, antigravity, all
      --dry-run       Show what would be installed without writing files
  -h, --help          Show this help message`);
}

function commandExists(cmd) {
  const whichCmd = process.platform === "win32" ? "where" : "which";
  const res = spawnSync(whichCmd, [cmd], { stdio: "ignore" });
  return res.status === 0;
}

function copyDir(src, dest, dryRun, label) {
  if (dryRun) {
    console.log(`[dry-run] Would install ${label} -> ${dest}`);
    return;
  }
  fs.mkdirSync(dest, { recursive: true });
  fs.cpSync(src, dest, { recursive: true, force: true });
  console.log(`Installed ${label} -> ${dest}`);
}

function copyClaudeCommand(destDir, dryRun) {
  if (!fs.existsSync(claudeCmdSrc)) return;
  if (dryRun) {
    console.log(`[dry-run] Would install Claude command -> ${path.join(destDir, "betterseo.md")}`);
    return;
  }
  fs.mkdirSync(destDir, { recursive: true });
  fs.copyFileSync(claudeCmdSrc, path.join(destDir, "betterseo.md"));
}

function runPythonScript(scriptName, scriptArgs) {
  const scriptPath = path.join(skillSrc, "scripts", scriptName);
  const py = process.platform === "win32" ? "python" : "python3";
  const res = spawnSync(py, [scriptPath, ...scriptArgs], { stdio: "inherit" });
  if (res.error) {
    console.error(`Failed to run ${py}: ${res.error.message}`);
    process.exit(1);
  }
  process.exit(res.status ?? 0);
}

if (args.includes("-h") || args.includes("--help")) {
  printHelp();
  process.exit(0);
}

if (args[0] === "audit") {
  runPythonScript("audit.py", args.slice(1));
}

if (args[0] === "sitemap") {
  runPythonScript("sitemap_check.py", args.slice(1));
}

let projectInstall = false;
let targetDir = process.cwd();
let agentFilter = "auto";
let dryRun = false;

for (let i = args[0] === "install" ? 1 : 0; i < args.length; i++) {
  const a = args[i];
  if (a === "-p" || a === "--project") {
    projectInstall = true;
  } else if (a === "-d" || a === "--dir") {
    targetDir = path.resolve(args[++i] || ".");
  } else if (a === "-a" || a === "--agent") {
    agentFilter = args[++i] || "auto";
  } else if (a === "--dry-run") {
    dryRun = true;
  } else {
    console.error(`Unknown option: ${a}`);
    printHelp();
    process.exit(1);
  }
}

const home = os.homedir();
let hasClaude = false;
let hasCodex = false;
let hasAgy = false;

if (agentFilter === "all") {
  hasClaude = hasCodex = hasAgy = true;
} else if (agentFilter !== "auto") {
  if (agentFilter === "claude") hasClaude = true;
  else if (agentFilter === "codex") hasCodex = true;
  else if (agentFilter === "antigravity") hasAgy = true;
  else {
    console.error(`Unknown agent: ${agentFilter}`);
    process.exit(1);
  }
} else {
  hasClaude = commandExists("claude") || fs.existsSync(path.join(home, ".claude"));
  hasCodex = commandExists("codex") || fs.existsSync(path.join(home, ".codex"));
  hasAgy = commandExists("agy") || fs.existsSync(path.join(home, ".gemini"));
}

if (!hasClaude && !hasCodex && !hasAgy) {
  const fallback = projectInstall
    ? path.join(targetDir, ".agents", "skills", "betterseo")
    : path.join(home, ".agents", "skills", "betterseo");
  copyDir(skillSrc, fallback, dryRun, "Cross-Agent");
  process.exit(0);
}

if (projectInstall) {
  if (hasClaude) {
    copyDir(skillSrc, path.join(targetDir, ".claude", "skills", "betterseo"), dryRun, "Claude Code (project)");
    copyClaudeCommand(path.join(targetDir, ".claude", "commands"), dryRun);
  }
  if (hasCodex) {
    copyDir(skillSrc, path.join(targetDir, ".codex", "skills", "betterseo"), dryRun, "Codex CLI (project)");
  }
  if (hasAgy) {
    copyDir(skillSrc, path.join(targetDir, ".agents", "skills", "betterseo"), dryRun, "Antigravity / Cross-Agent (project)");
  }
} else {
  if (hasClaude) {
    copyDir(skillSrc, path.join(home, ".claude", "skills", "betterseo"), dryRun, "Claude Code (global)");
    copyClaudeCommand(path.join(home, ".claude", "commands"), dryRun);
  }
  if (hasCodex) {
    copyDir(skillSrc, path.join(home, ".codex", "skills", "betterseo"), dryRun, "Codex CLI (global)");
  }
  if (hasAgy) {
    copyDir(skillSrc, path.join(home, ".gemini", "config", "skills", "betterseo"), dryRun, "Google Antigravity (global)");
    copyDir(skillSrc, path.join(home, ".agents", "skills", "betterseo"), dryRun, "Cross-Agent (global)");
  }
}

console.log("\nDone! Trigger the skill in your agent with: /betterseo setup");
