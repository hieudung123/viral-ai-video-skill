import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(libRoot, '..');
const examplesDir = path.join(libRoot, 'examples');
const auditScript = path.join(repoRoot, 'scripts', 'preflight_audit.py');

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

function main() {
  const pythonBin = resolvePython();
  const files = fs
    .readdirSync(examplesDir)
    .filter((f) => f.toLowerCase().endsWith('.md'))
    .sort();

  if (files.length === 0) {
    console.error(`[audit:all] No markdown scripts found in ${examplesDir}`);
    process.exit(1);
  }

  let passed = 0;
  const failed = [];

  for (const file of files) {
    const absPath = path.join(examplesDir, file);
    const res = spawnSync(pythonBin, [auditScript, absPath, '--strict'], {
      cwd: repoRoot,
      stdio: 'inherit',
      shell: false,
    });
    if (res.status === 0) {
      passed += 1;
    } else {
      failed.push(file);
    }
  }

  console.log(`\n[audit:all] Summary: ${passed}/${files.length} scripts PASSED --strict`);
  if (failed.length > 0) {
    console.error(`[audit:all] FAILED: ${failed.join(', ')}`);
    process.exit(1);
  }
}

main();
