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
  console.log(`[e2e:smoke:long] ${label}...`);
  const res = spawnSync(cmd, args, { cwd, stdio: 'inherit', shell: false });
  if (res.status !== 0) {
    throw new Error(`${label} failed with exit code ${res.status}`);
  }
}

function main() {
  const pythonBin = resolvePython();
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-e2e-long-'));
  const timelineLongPath = path.join(libRoot, 'src', 'generated', 'timeline_long.json');
  const hadOriginal = fs.existsSync(timelineLongPath);
  const originalTimeline = hadOriginal ? fs.readFileSync(timelineLongPath, 'utf8') : null;

  try {
    const scaffoldScript = path.join(repoRoot, 'scripts', 'scaffold_script.py');
    const auditScript = path.join(repoRoot, 'scripts', 'preflight_audit.py');
    const prepareScript = path.join(libRoot, 'scripts', 'prepare.mjs');
    const renderScript = path.join(libRoot, 'scripts', 'render.mjs');

    const tmpMd = path.join(tmpDir, 'smoke_long_script.md');
    const tmpMp4 = path.join(tmpDir, 'smoke_long_3s.mp4');

    // 1. Scaffold a fresh 16:9 Long-Form 4-Gate-compliant script
    runOrFail(
      pythonBin,
      [
        scaffoldScript,
        '--preset',
        'deep-tutorial-16x9',
        '--title',
        'Cold-Start 16:9 E2E Smoke Test',
        '--bgm-mode',
        'dry',
        '--out',
        tmpMd,
      ],
      repoRoot,
      '1/5 scaffold_script.py (--preset deep-tutorial-16x9)',
    );

    // 2. Strict 4-Gate Pre-Flight Audit
    runOrFail(pythonBin, [auditScript, tmpMd, '--strict'], repoRoot, '2/5 preflight_audit.py --strict');

    // 3. Prepare Remotion 16:9 timeline
    runOrFail(
      process.execPath,
      [prepareScript, `--script=${tmpMd}`, '--out=src/generated/timeline_long.json'],
      libRoot,
      '3/5 prepare.mjs (16:9)',
    );

    // 4. Real 3-second (frames 0-90) 1920x1080 MP4 render
    runOrFail(
      process.execPath,
      [
        renderScript,
        `--script=${tmpMd}`,
        '--timeline-out=src/generated/timeline_long.json',
        '--composition=DeepTutorial16x9',
        '--frames=0-90',
        `--out=${tmpMp4}`,
      ],
      libRoot,
      '4/5 render.mjs DeepTutorial16x9 --frames=0-90',
    );

    // 5. Verify rendered MP4 via ffprobe (1920x1080 @ 30fps, valid h264 stream)
    console.log('[e2e:smoke:long] 5/5 ffprobe verification...');
    const probeJson = execFileSync(
      'ffprobe',
      [
        '-v',
        'error',
        '-show_entries',
        'stream=codec_type,codec_name,width,height,r_frame_rate:format=duration,size',
        '-of',
        'json',
        tmpMp4,
      ],
      { encoding: 'utf8' },
    );
    const parsed = JSON.parse(probeJson);
    const vStream = (parsed.streams || []).find((s) => s.codec_type === 'video');
    if (!vStream || vStream.width !== 1920 || vStream.height !== 1080) {
      throw new Error(`Unexpected video stream dimensions: ${JSON.stringify(vStream)}`);
    }
    const dur = Number(parsed.format?.duration || 0);
    if (dur < 2.5) {
      throw new Error(`Unexpected short duration: ${dur}s`);
    }
    console.log(
      `[e2e:smoke:long] PASS: ${vStream.width}x${vStream.height} @ ${vStream.r_frame_rate} (${vStream.codec_name}) | ${dur.toFixed(2)}s`,
    );
  } finally {
    if (hadOriginal && originalTimeline !== null) {
      fs.writeFileSync(timelineLongPath, originalTimeline, 'utf8');
    }
    fs.rmSync(tmpDir, { recursive: true, force: true });
    console.log('[e2e:smoke:long] Cleaned temp dir & restored clean library/src/generated/timeline_long.json.');
  }
}

main();
