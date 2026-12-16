import { spawnSync, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..');

function runNode(scriptPath, args = []) {
  const res = spawnSync(process.execPath, [scriptPath, ...args], {
    cwd: rootDir,
    stdio: 'inherit',
    shell: false,
  });
  if (res.status !== 0) process.exit(res.status ?? 1);
}

function main() {
  const cliArgs = process.argv.slice(2);
  let outFile = 'out/short.mp4';
  let framesArg = null;
  let composition = 'ViralVideo';
  let scriptArg = null;
  let timingArg = null;
  let timelineOutArg = null;
  let mediaDirArg = null;

  for (const a of cliArgs) {
    if (a.startsWith('--out=')) outFile = a.slice('--out='.length);
    else if (a.startsWith('--frames=')) framesArg = a.slice('--frames='.length);
    else if (a.startsWith('--composition=')) composition = a.slice('--composition='.length);
    else if (a.startsWith('--script=')) scriptArg = a.slice('--script='.length);
    else if (a.startsWith('--timing=')) timingArg = a.slice('--timing='.length);
    else if (a.startsWith('--timeline-out=')) timelineOutArg = a.slice('--timeline-out='.length);
    else if (a.startsWith('--media-dir=')) mediaDirArg = a.slice('--media-dir='.length);
  }

  const prepareArgs = [];
  if (scriptArg) prepareArgs.push(`--script=${scriptArg}`);
  if (timingArg) prepareArgs.push(`--timing=${timingArg}`);
  if (timelineOutArg) prepareArgs.push(`--out=${timelineOutArg}`);
  if (mediaDirArg) prepareArgs.push(`--media-dir=${mediaDirArg}`);
  runNode(path.join(rootDir, 'scripts', 'prepare.mjs'), prepareArgs);

  const absOut = path.resolve(rootDir, outFile);
  fs.mkdirSync(path.dirname(absOut), { recursive: true });

  const remotionCli = path.join(rootDir, 'node_modules', '@remotion', 'cli', 'remotion-cli.js');
  const remotionArgs = [
    'render', 'src/index.ts', composition, outFile,
    '--codec=h264', '--audio-codec=aac', '--audio-bitrate=192k',
    '--pixel-format=yuv420p', '--crf=18', '--concurrency=4', '--timeout=120000',
  ];
  if (framesArg) remotionArgs.push(`--frames=${framesArg}`);

  console.log(`[render] Rendering ${composition} -> ${outFile}`);
  runNode(remotionCli, remotionArgs);

  if (fs.existsSync(absOut)) {
    try {
      const probe = execFileSync(
        'ffprobe',
        ['-v', 'error', '-show_entries', 'stream=codec_type,width,height,codec_name:format=duration,size', '-of', 'json', absOut],
        { encoding: 'utf8' },
      );
      const parsed = JSON.parse(probe);
      const v = (parsed.streams || []).find((s) => s.codec_type === 'video');
      const dur = Number(parsed.format?.duration || 0).toFixed(2);
      const mb = (Number(parsed.format?.size || 0) / (1024 * 1024)).toFixed(2);
      console.log(`[render] Verified: ${v?.width}x${v?.height} (${v?.codec_name}) | ${dur}s | ${mb} MB`);
    } catch {
      console.log(`[render] Complete: ${absOut}`);
    }
  }
}

main();
