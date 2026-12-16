import { spawnSync } from 'node:child_process';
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

function main() {
  const pythonBin = resolvePython();
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-cut-smoke-'));
  try {
    const cutPlanner = path.join(repoRoot, 'scripts', 'cut_planner.py');
    const applyScript = path.join(libRoot, 'scripts', 'apply-cut-plan.mjs');
    const baseTimelinePath = path.join(libRoot, 'src', 'generated', 'timeline.json');

    // Create synthetic timing JSON with 2 hook cuts, 1 dramatic pause, and 1 dead-air gap > 600ms
    const timingPath = path.join(tmpDir, 'timing.json');
    const planPath = path.join(tmpDir, 'cut_plan.json');
    const outTimelinePath = path.join(tmpDir, 'timeline_with_cuts.json');

    const timingData = {
      total_duration_s: 12.0,
      shots: [
        { id: 'S01', start_s: 0.1, end_s: 1.6, text: 'Stop paying monthly' },
        { id: 'S02', start_s: 1.95, end_s: 3.6, text: 'Use this free workflow' },
        { id: 'S03', start_s: 4.05, end_s: 6.5, text: 'Watch the live result' },
        { id: 'S04', start_s: 7.45, end_s: 11.8, text: 'Save four hours weekly' },
      ],
    };
    fs.writeFileSync(timingPath, JSON.stringify(timingData, null, 2), 'utf8');

    // 1. Run cut_planner.py --json
    const planRes = spawnSync(pythonBin, [cutPlanner, '--timing', timingPath, '--format', 'short', '--json'], {
      cwd: repoRoot,
      encoding: 'utf8',
      shell: false,
    });
    if (planRes.status !== 0) {
      throw new Error(`cut_planner.py failed: ${planRes.stderr}`);
    }
    fs.writeFileSync(planPath, planRes.stdout, 'utf8');

    // 2. Test --dry-run (must not create outTimelinePath)
    const dryRes = spawnSync(
      process.execPath,
      [applyScript, '--plan', planPath, '--timeline', baseTimelinePath, '--out', outTimelinePath, '--dry-run'],
      { cwd: libRoot, stdio: 'inherit', shell: false },
    );
    if (dryRes.status !== 0 || fs.existsSync(outTimelinePath)) {
      throw new Error('--dry-run failed or unexpectedly wrote output file.');
    }

    // 3. Apply twice to verify idempotency and preservation of existing fields
    for (let pass = 1; pass <= 2; pass++) {
      const targetIn = pass === 1 ? baseTimelinePath : outTimelinePath;
      const res = spawnSync(
        process.execPath,
        [applyScript, '--plan', planPath, '--timeline', targetIn, '--out', outTimelinePath],
        { cwd: libRoot, stdio: 'inherit', shell: false },
      );
      if (res.status !== 0) throw new Error(`apply-cut-plan.mjs failed on pass ${pass}`);
    }

    const base = JSON.parse(fs.readFileSync(baseTimelinePath, 'utf8'));
    const result = JSON.parse(fs.readFileSync(outTimelinePath, 'utf8'));
    if (!Array.isArray(result.meta?.punchInMarkers) || result.meta.punchInMarkers.length < 2) {
      throw new Error(`Expected >= 2 punchInMarkers, got ${JSON.stringify(result.meta?.punchInMarkers)}`);
    }
    if (!Array.isArray(result.meta?.deadAirTrims) || result.meta.deadAirTrims.length < 1) {
      throw new Error(`Expected >= 1 deadAirTrims, got ${JSON.stringify(result.meta?.deadAirTrims)}`);
    }
    if (result.shots?.length !== base.shots?.length || result.captions?.length !== base.captions?.length) {
      throw new Error('Existing shots/captions schema was altered!');
    }
    console.log(
      `[apply:cuts:smoke] PASS: ${result.meta.punchInMarkers.length} punchInMarkers, ${result.meta.deadAirTrims.length} deadAirTrims (idempotent, schema preserved).`,
    );
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main();
