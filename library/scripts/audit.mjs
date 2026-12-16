import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..');
const repoRoot = path.resolve(rootDir, '..');

function resolvePython() {
  if (process.env.VIRAL_VIDEO_PYTHON && fs.existsSync(process.env.VIRAL_VIDEO_PYTHON)) {
    return process.env.VIRAL_VIDEO_PYTHON;
  }
  const candidates = [
    path.join(repoRoot, '.venv', 'Scripts', 'python.exe'),
    path.join(repoRoot, '.venv', 'bin', 'python'),
  ];
  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  return 'python';
}

function resolveRelativePath(p) {
  if (!p) return p;
  if (path.isAbsolute(p)) return p;
  const fromLib = path.resolve(rootDir, p);
  if (fs.existsSync(fromLib)) return fromLib;
  const fromRepo = path.resolve(repoRoot, p);
  if (fs.existsSync(fromRepo)) return fromRepo;
  return fromLib;
}

const rawArgs = process.argv.slice(2);
const resolvedArgs = [];
let hasTarget = false;

for (let i = 0; i < rawArgs.length; i++) {
  const a = rawArgs[i];
  if (a === '--timing' && rawArgs[i + 1]) {
    resolvedArgs.push('--timing', resolveRelativePath(rawArgs[++i]));
  } else if (a.startsWith('--timing=')) {
    resolvedArgs.push(`--timing=${resolveRelativePath(a.slice('--timing='.length))}`);
  } else if (!a.startsWith('-') && !hasTarget) {
    resolvedArgs.push(resolveRelativePath(a));
    hasTarget = true;
  } else {
    resolvedArgs.push(a);
  }
}

if (!hasTarget) {
  resolvedArgs.unshift(path.join(rootDir, 'examples', 'short_tool_replace.md'));
}

const auditScript = path.join(repoRoot, 'scripts', 'preflight_audit.py');
const res = spawnSync(resolvePython(), [auditScript, ...resolvedArgs], {
  cwd: rootDir,
  stdio: 'inherit',
  shell: false,
});
process.exit(res.status ?? 1);
