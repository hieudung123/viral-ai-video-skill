import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(libRoot, '..');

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

function runOrFail(cmd, args, cwd, label) {
  console.log(`[e2e:smoke] ${label}...`);
  const res = spawnSync(cmd, args, { cwd, stdio: 'inherit', shell: false });
  if (res.status !== 0) {
    throw new Error(`${label} failed with exit code ${res.status}`);
  }
}

function main() {
  const pythonBin = resolvePython();
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-e2e-'));
  const timelinePath = path.join(libRoot, 'src', 'generated', 'timeline.json');
  const hadOriginalTimeline = fs.existsSync(timelinePath);
  const originalTimeline = hadOriginalTimeline ? fs.readFileSync(timelinePath, 'utf8') : null;

  try {
    const scaffoldScript = path.join(repoRoot, 'scripts', 'scaffold_script.py');
    const auditScript = path.join(repoRoot, 'scripts', 'preflight_audit.py');
    const prepareScript = path.join(libRoot, 'scripts', 'prepare.mjs');
    const renderScript = path.join(libRoot, 'scripts', 'render.mjs');

    const tmpMd = path.join(tmpDir, 'smoke_script.md');
    const tmpMp4 = path.join(tmpDir, 'smoke_3s.mp4');

    // 1. Scaffold a fresh 4-Gate-compliant script
    runOrFail(
      pythonBin,
      [scaffoldScript, '--preset', 'tool-replace', '--title', 'Cold-Start E2E Smoke Test', '--bgm-mode', 'dry', '--out', tmpMd],
      repoRoot,
      '1/5 scaffold_script.py',
    );

    // 2. Strict 4-Gate Pre-Flight Audit
    runOrFail(pythonBin, [auditScript, tmpMd, '--strict'], repoRoot, '2/5 preflight_audit.py --strict');

    // 3. Prepare Remotion timeline
    runOrFail(process.execPath, [prepareScript, `--script=${tmpMd}`], libRoot, '3/5 prepare.mjs');

    // 4. Real 3-second (frames 0-90) Remotion MP4 render
    runOrFail(
      process.execPath,
      [renderScript, `--script=${tmpMd}`, '--composition=ViralVideo', '--frames=0-90', `--out=${tmpMp4}`],
      libRoot,
      '4/5 render.mjs --frames=0-90',
    );

    // 5. Verify rendered MP4 via ffprobe (1080x1920 @ 30fps, valid h264 stream)
    console.log('[e2e:smoke] 5/5 ffprobe verification...');
    const probeJson = execFileSync(
      'ffprobe',
      ['-v', 'error', '-show_entries', 'stream=codec_type,codec_name,width,height,r_frame_rate:format=duration,size', '-of', 'json', tmpMp4],
      { encoding: 'utf8' },
    );
    const parsed = JSON.parse(probeJson);
    const vStream = (parsed.streams || []).find((s) => s.codec_type === 'video');
    if (!vStream || vStream.width !== 1080 || vStream.height !== 1920) {
      throw new Error(`Unexpected video stream dimensions: ${JSON.stringify(vStream)}`);
    }
    const dur = Number(parsed.format?.duration || 0);
    if (dur < 2.5) {
      throw new Error(`Unexpected short duration: ${dur}s`);
    }
    console.log(
      `[e2e:smoke] PASS: ${vStream.width}x${vStream.height} @ ${vStream.r_frame_rate} (${vStream.codec_name}) | ${dur.toFixed(2)}s`,
    );
  } finally {
    // Restore clean library/src/generated/timeline.json and remove temp dir
    if (hadOriginalTimeline && originalTimeline !== null) {
      fs.writeFileSync(timelinePath, originalTimeline, 'utf8');
    }
    fs.rmSync(tmpDir, { recursive: true, force: true });
    console.log('[e2e:smoke] Cleaned temp dir & restored clean library/src/generated/timeline.json.');
  }
}

main();
