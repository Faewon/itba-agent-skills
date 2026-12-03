#!/usr/bin/env node
/**
 * Zero-Dependency Cross-Platform NPX / CLI Installer & Launcher for ITBA Agent Skills.
 *
 * Works via:
 *   npx itba-agent-skills --lang en --target antigravity --global
 *   npx github:Faewon/itba-agent-skills --lang vi --target claude --global
 *   npx itba-agent-skills --lang ja --list
 *   npx itba-agent-skills search "eKYC idempotency" --top 5
 *   npx itba-agent-skills mcp
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, "..");

const VALID_LANGS = new Set(["en", "vi", "zh", "ja"]);
const ALL_TARGETS = ["antigravity", "claude", "cursor", "copilot", "codex", "windsurf"];
const PYTHON_SUBCOMMANDS = new Set([
  "search",
  "blueprint",
  "audit",
  "rtm",
  "portal",
  "backlog",
  "wiki",
  "office",
  "score",
  "validate-skills",
  "validate-data",
  "validate-triggers",
  "docs-site",
  "mcp",
  "doctor",
]);

function readVersion() {
  try {
    const pkg = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, "package.json"), "utf8"));
    return pkg.version || "1.1.0";
  } catch {
    return "1.1.0";
  }
}

function printHelp() {
  const v = readVersion();
  console.log(`ITBA Agent Skills v${v} (Zero-Dependency NPX Installer & Offline CLI)

Install Skills (1 Command):
  npx itba-agent-skills [--lang en|vi|zh|ja] [--target <platform>] [--skill a,b] --global
  npx itba-agent-skills [--lang en|vi|zh|ja] [--target <platform>] [--skill a,b] --workspace <dir>
  npx itba-agent-skills [--lang en|vi|zh|ja] --list

Platforms (--target):
  antigravity (default) | claude | cursor | copilot | codex | windsurf | all

Offline Toolkit Commands (requires Python 3.9+, stdlib only):
  npx itba-agent-skills search "<query>" --top 5
  npx itba-agent-skills blueprint "<domain>" --project "<name>" --perspective agile
  npx itba-agent-skills score <spec-dir>
  npx itba-agent-skills portal <spec-dir> -o ./portal.html
  npx itba-agent-skills backlog <spec-dir> --format linear -o ./linear.csv
  npx itba-agent-skills wiki <spec-dir> --format confluence -o ./confluence/
  npx itba-agent-skills rtm <spec-dir> --md ./rtm.md --html ./rtm.html
  npx itba-agent-skills office --docx <spec-dir> -o ./spec.docx
  npx itba-agent-skills mcp
  npx itba-agent-skills doctor

Examples:
  npx itba-agent-skills --lang en --target claude --global
  npx itba-agent-skills --lang vi --target antigravity --global
  npx itba-agent-skills --lang zh --target cursor --skill ba-brd-writer,ba-erd-data-model --workspace .
  npx github:Faewon/itba-agent-skills --lang ja --target all --global`);
}

function resolveDestination(target, mode, workspace) {
  if (mode === "global") {
    const home = os.homedir();
    switch (target) {
      case "antigravity":
        return path.join(home, ".gemini", "config", "skills");
      case "claude":
        return path.join(home, ".claude", "skills");
      case "cursor":
        return path.join(home, ".cursor", "skills");
      case "copilot":
        return path.join(home, ".copilot", "skills");
      case "codex":
        return path.join(home, ".codex", "skills");
      case "windsurf":
        return path.join(home, ".codeium", "windsurf", "skills");
      default:
        throw new Error(`Unknown target: ${target}`);
    }
  }
  const base = path.resolve(workspace);
  switch (target) {
    case "antigravity":
      return path.join(base, ".agents", "skills");
    case "claude":
      return path.join(base, ".claude", "skills");
    case "cursor":
      return path.join(base, ".cursor", "skills");
    case "copilot":
      return path.join(base, ".github", "skills");
    case "codex":
      return path.join(base, ".codex", "skills");
    case "windsurf":
      return path.join(base, ".windsurf", "skills");
    default:
      throw new Error(`Unknown target: ${target}`);
  }
}

function listSkillNames(lang) {
  const srcDir = path.join(REPO_ROOT, "skills", lang);
  if (!fs.existsSync(srcDir)) {
    throw new Error(`Skills directory not found: ${srcDir}`);
  }
  return fs
    .readdirSync(srcDir, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(srcDir, d.name, "SKILL.md")))
    .map((d) => d.name)
    .sort();
}

function copySkillClean(src, dst) {
  if (fs.existsSync(dst)) {
    fs.rmSync(dst, { recursive: true, force: true });
  }
  fs.cpSync(src, dst, {
    recursive: true,
    filter: (sourcePath) => {
      const base = path.basename(sourcePath);
      if (base === "__pycache__" || base === ".DS_Store" || base.endsWith(".pyc")) {
        return false;
      }
      return true;
    },
  });
}

function detectPython() {
  for (const candidate of process.platform === "win32" ? ["python", "python3", "py"] : ["python3", "python"]) {
    const res = spawnSync(candidate, ["--version"], { stdio: "ignore" });
    if (res.status === 0) {
      return candidate;
    }
  }
  return null;
}

function forwardToPython(args) {
  const py = detectPython();
  if (!py) {
    console.error("[ERROR] Python 3.9+ is required for offline CLI/MCP commands (none found on PATH).");
    process.exit(1);
  }
  const scriptPath = path.join(REPO_ROOT, "scripts", "itba.py");
  const res = spawnSync(py, [scriptPath, ...args], {
    stdio: "inherit",
    cwd: process.cwd(),
  });
  process.exit(res.status ?? 1);
}

function runInstaller(argv) {
  let lang = "en";
  let target = "antigravity";
  let mode = "";
  let workspace = "";
  let skillFilter = "";
  let listOnly = false;

  const args = argv[0] === "install" ? argv.slice(1) : argv;

  for (let i = 0; i < args.length; i += 1) {
    const tok = args[i];
    if (tok === "-h" || tok === "--help") {
      printHelp();
      return 0;
    }
    if (tok === "-v" || tok === "--version") {
      console.log(`itba-agent-skills ${readVersion()}`);
      return 0;
    }
    if (tok === "--lang" || tok === "-l") {
      if (i + 1 >= args.length) {
        console.error("[ERROR] Missing value for --lang");
        return 1;
      }
      lang = args[++i];
    } else if (tok === "--target" || tok === "-t") {
      if (i + 1 >= args.length) {
        console.error("[ERROR] Missing value for --target");
        return 1;
      }
      target = args[++i];
    } else if (tok === "--skill" || tok === "--skills" || tok === "-s") {
      if (i + 1 >= args.length) {
        console.error("[ERROR] Missing value for --skill");
        return 1;
      }
      skillFilter = args[++i];
    } else if (tok === "--list") {
      listOnly = true;
    } else if (tok === "--global" || tok === "-g") {
      mode = "global";
    } else if (tok === "--workspace" || tok === "-w") {
      if (i + 1 >= args.length) {
        console.error("[ERROR] Missing value for --workspace");
        return 1;
      }
      mode = "workspace";
      workspace = args[++i];
    } else {
      console.error(`[ERROR] Unknown argument: ${tok}\nRun with --help to see usage.`);
      return 2;
    }
  }

  if (!VALID_LANGS.has(lang)) {
    console.error(`[ERROR] Invalid --lang '${lang}'. Expected one of: en, vi, zh, ja.`);
    return 1;
  }

  const available = listSkillNames(lang);

  if (listOnly) {
    console.log(`Available ITBA Agent Skills (${lang} — ${available.length} skills):`);
    for (const s of available) {
      console.log(`  - ${s}`);
    }
    return 0;
  }

  if (!mode) {
    printHelp();
    console.error("\n[ERROR] Specify either --global or --workspace <dir> (or use --list).");
    return 1;
  }

  const targets = target === "all" ? ALL_TARGETS : [target];
  for (const t of targets) {
    if (!ALL_TARGETS.includes(t)) {
      console.error(`[ERROR] Invalid --target '${t}'. Expected one of: ${ALL_TARGETS.join(", ")}, all.`);
      return 1;
    }
  }

  let selected = available;
  if (skillFilter.trim()) {
    const requested = skillFilter
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);
    const missing = requested.filter((s) => !available.includes(s));
    if (missing.length > 0) {
      console.error(`[ERROR] Unknown skill(s) for lang='${lang}': ${missing.join(", ")}`);
      return 1;
    }
    selected = requested;
  }

  const srcLangDir = path.join(REPO_ROOT, "skills", lang);
  for (const t of targets) {
    const destRoot = resolveDestination(t, mode, workspace);
    fs.mkdirSync(destRoot, { recursive: true });
    for (const skillName of selected) {
      copySkillClean(path.join(srcLangDir, skillName), path.join(destRoot, skillName));
    }
    console.log(`[PASS] Installed ${selected.length} ITBA skill(s) (${lang}) -> ${destRoot} [${t}]`);
  }
  return 0;
}

const rawArgs = process.argv.slice(2);
if (rawArgs.length === 0 || rawArgs[0] === "-h" || rawArgs[0] === "--help" || rawArgs[0] === "help") {
  printHelp();
  process.exit(0);
}
if (rawArgs[0] === "-v" || rawArgs[0] === "--version" || rawArgs[0] === "version") {
  console.log(`itba-agent-skills ${readVersion()}`);
  process.exit(0);
}
if (PYTHON_SUBCOMMANDS.has(rawArgs[0])) {
  forwardToPython(rawArgs);
} else {
  process.exit(runInstaller(rawArgs));
}
