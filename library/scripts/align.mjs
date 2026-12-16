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
    path.join(rootDir, '.venv', 'Scripts', 'python.exe'),
    path.join(repoRoot, '.venv', 'bin', 'python'),
  ];
  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  return 'python';
}

function main() {
  const rawArgs = process.argv.slice(2);
  let scriptPath = 'examples/short_tool_replace.md';
  let outDir = 'examples';
  let facePath = null;
  let voicePath = null;
  let trimSilence = false;
  let renderAfter = false;
  const passthrough = [];

  for (let i = 0; i < rawArgs.length; i++) {
    const a = rawArgs[i];
    if (a === '--render') renderAfter = true;
    else if (a === '--trim-silence') trimSilence = true;
    else if (a.startsWith('--face=')) facePath = a.slice('--face='.length);
    else if (a === '--face' && rawArgs[i + 1]) facePath = rawArgs[++i];
    else if (a.startsWith('--voice=')) voicePath = a.slice('--voice='.length);
    else if (a === '--voice' && rawArgs[i + 1]) voicePath = rawArgs[++i];
    else if (a.startsWith('--script=')) scriptPath = a.slice('--script='.length);
    else if (a === '--script' && rawArgs[i + 1]) scriptPath = rawArgs[++i];
    else if (a.startsWith('--out-dir=')) outDir = a.slice('--out-dir='.length);
    else if (a === '--out-dir' && rawArgs[i + 1]) outDir = rawArgs[++i];
    else passthrough.push(a);
  }

  const pyArgs = [path.join(rootDir, 'scripts', 'align_voice.py'), '--script', scriptPath, '--out-dir', outDir];
  if (facePath) pyArgs.push('--face', facePath);
  else if (voicePath) pyArgs.push('--voice', voicePath);
  if (trimSilence) pyArgs.push('--trim-silence');
  pyArgs.push(...passthrough);

  const pythonBin = resolvePython();
  console.log(`[align] Running offline voice aligner (${path.basename(pythonBin)})...`);
  const res = spawnSync(pythonBin, pyArgs, { cwd: rootDir, stdio: 'inherit', shell: false });
  if (res.status !== 0) process.exit(res.status ?? 1);

  if (renderAfter) {
    const renderRes = spawnSync(process.execPath, [path.join(rootDir, 'scripts', 'render.mjs')], {
      cwd: rootDir,
      stdio: 'inherit',
      shell: false,
    });
    process.exit(renderRes.status ?? 1);
  }
}

main();
