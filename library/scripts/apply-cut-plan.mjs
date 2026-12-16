import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');

function readJsonUtf8(filePath) {
  const raw = fs.readFileSync(filePath, 'utf8').replace(/^\uFEFF/, '');
  return JSON.parse(raw);
}

function parseArgs(argv) {
  let planPath = null;
  let timelinePath = path.join(libRoot, 'src', 'generated', 'timeline.json');
  let outPath = null;
  let dryRun = false;

  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') {
      dryRun = true;
    } else if (a.startsWith('--plan=')) {
      planPath = path.resolve(libRoot, a.slice('--plan='.length));
    } else if (a === '--plan' && argv[i + 1]) {
      planPath = path.resolve(libRoot, argv[++i]);
    } else if (a.startsWith('--timeline=')) {
      timelinePath = path.resolve(libRoot, a.slice('--timeline='.length));
    } else if (a === '--timeline' && argv[i + 1]) {
      timelinePath = path.resolve(libRoot, argv[++i]);
    } else if (a.startsWith('--out=')) {
      outPath = path.resolve(libRoot, a.slice('--out='.length));
    } else if (a === '--out' && argv[i + 1]) {
      outPath = path.resolve(libRoot, argv[++i]);
    } else if (a === '--help' || a === '-h') {
      console.log(
        'Usage: node scripts/apply-cut-plan.mjs --plan <plan.json> [--timeline src/generated/timeline.json] [--out <out.json>] [--dry-run]',
      );
      process.exit(0);
    }
  }

  return {
    planPath,
    timelinePath,
    outPath: outPath || timelinePath,
    dryRun,
  };
}

function main() {
  const { planPath, timelinePath, outPath, dryRun } = parseArgs(process.argv.slice(2));

  if (!planPath || !fs.existsSync(planPath)) {
    console.error(`[apply:cuts] Error: --plan file not found: ${planPath || '(missing)'}`);
    process.exit(2);
  }
  if (!fs.existsSync(timelinePath)) {
    console.error(`[apply:cuts] Error: --timeline file not found: ${timelinePath}`);
    process.exit(2);
  }

  const plan = readJsonUtf8(planPath);
  const timeline = readJsonUtf8(timelinePath);
  if (!timeline.meta || typeof timeline.meta !== 'object') {
    console.error('[apply:cuts] Error: invalid timeline JSON (missing meta object).');
    process.exit(2);
  }

  const fps = Number(timeline.meta.fps) || 30;
  const totalFrames = Number(timeline.meta.totalFrames) || 0;
  const maxFrame = totalFrames > 0 ? totalFrames - 1 : Number.MAX_SAFE_INTEGER;

  const rawTriggers = Array.isArray(plan.cut_triggers) ? plan.cut_triggers : [];
  const seenFrames = new Set();
  const punchInMarkers = [];
  for (const c of rawTriggers) {
    const timeSec = Number(c.time_s ?? c.timeSec ?? 0);
    if (Number.isNaN(timeSec)) continue;
    const frame = Math.max(0, Math.min(maxFrame, Math.round(timeSec * fps)));
    if (seenFrames.has(frame)) continue;
    seenFrames.add(frame);
    punchInMarkers.push({
      frame,
      timeSec: Number(timeSec.toFixed(3)),
      pauseMs: Number(c.pause_ms ?? c.pauseMs ?? 0),
      triggerType: String(c.trigger_type || c.triggerType || 'PUNCH_IN_115PCT'),
      zoom: String(c.zoom || '1.15x'),
      cueText: String(c.cue_text || c.cueText || ''),
    });
  }
  punchInMarkers.sort((a, b) => a.frame - b.frame);

  const rawTrims = Array.isArray(plan.dead_air_trims) ? plan.dead_air_trims : [];
  const deadAirTrims = rawTrims
    .map((t) => {
      const startSec = Number(t.start_s ?? t.startSec ?? 0);
      const endSec = Number(t.end_s ?? t.endSec ?? startSec);
      return {
        startFrame: Math.max(0, Math.min(maxFrame, Math.round(startSec * fps))),
        endFrame: Math.max(0, Math.min(maxFrame, Math.round(endSec * fps))),
        startSec: Number(startSec.toFixed(3)),
        endSec: Number(endSec.toFixed(3)),
        durationMs: Number(t.duration_ms ?? t.durationMs ?? Math.round((endSec - startSec) * 1000)),
        action: String(t.action || 'JUMP_CUT_TRIM'),
        targetMs: Number(t.target_ms ?? t.targetMs ?? 240),
        reason: String(t.reason || 'Dead air > 600ms'),
      };
    })
    .sort((a, b) => a.startFrame - b.startFrame);

  // Idempotently attach to timeline.meta while preserving all existing fields
  const updated = {
    ...timeline,
    meta: {
      ...timeline.meta,
      punchInMarkers,
      deadAirTrims,
    },
  };

  console.log(
    `[apply:cuts] Mapped ${punchInMarkers.length} punchInMarkers & ${deadAirTrims.length} deadAirTrims (fps=${fps})`,
  );

  if (dryRun) {
    console.log(`[apply:cuts] --dry-run enabled; no file written (target: ${outPath}).`);
    return;
  }

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(updated, null, 2) + '\n', 'utf8');
  console.log(`[apply:cuts] Wrote updated timeline -> ${path.relative(libRoot, outPath)}`);
}

main();
