import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');

const DEFAULT_AVAILABLE_SFX = ['pop', 'click', 'ding', 'whoosh', 'highlight', 'slide', 'tick'];

const SHOT_TYPE_SFX = {
  HIGHLIGHT_SWEEP: 'highlight',
  PROOF_CARD: 'pop',
  CAROUSEL: 'slide',
  RADIAL_ROADMAP: 'ding',
  SCREEN: 'click',
  PIP_SCREENCAST: 'click',
  CONTRARIAN_SPLIT: 'whoosh',
  CONCEPT_DIAGRAM: 'slide',
  SPLIT: 'whoosh',
  FACE: 'whoosh',
};

function parseArgs(argv) {
  const args = {
    timeline: path.join(libRoot, 'src', 'generated', 'timeline.json'),
    out: null,
    forceSfx: false,
    dryRun: false,
    maxHeadroomDb: -12,
    minGapFrames: 8,
    json: false,
  };

  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--force-sfx') args.forceSfx = true;
    else if (a === '--dry-run') args.dryRun = true;
    else if (a === '--json') args.json = true;
    else if (a.startsWith('--timeline=')) args.timeline = path.resolve(libRoot, a.slice('--timeline='.length));
    else if (a === '--timeline' && argv[i + 1]) args.timeline = path.resolve(libRoot, argv[++i]);
    else if (a.startsWith('--out=')) args.out = path.resolve(libRoot, a.slice('--out='.length));
    else if (a === '--out' && argv[i + 1]) args.out = path.resolve(libRoot, argv[++i]);
    else if (a.startsWith('--max-headroom-db=')) args.maxHeadroomDb = Number(a.slice('--max-headroom-db='.length));
    else if (a === '--max-headroom-db' && argv[i + 1]) args.maxHeadroomDb = Number(argv[++i]);
    else if (a.startsWith('--min-gap-frames=')) args.minGapFrames = Number(a.slice('--min-gap-frames='.length));
    else if (a === '--min-gap-frames' && argv[i + 1]) args.minGapFrames = Number(argv[++i]);
  }
  if (!args.out) args.out = args.timeline;
  return args;
}

function clampGain(targetLinear, baseSfxVol, maxEffectiveGain) {
  const cappedLinear = Math.min(targetLinear, maxEffectiveGain);
  const safeBase = Math.max(0.05, baseSfxVol);
  return Number(Math.min(1.0, Math.max(0.05, cappedLinear / safeBase)).toFixed(3));
}

function planEditorialSfx(timeline, opts) {
  const { meta, shots } = timeline;
  const maxLinearFromDb = Math.pow(10, Math.min(-12, opts.maxHeadroomDb) / 20);
  const maxEffectiveGain = Math.min(0.25, Math.max(0.05, maxLinearFromDb));
  const minGapFrames = Math.max(4, Math.round(opts.minGapFrames || 8));
  const baseSfxVol = meta.volumes?.sfx ?? 0.35;
  const fps = Math.max(1, meta.fps || 30);

  const hasBgm = Boolean(meta.media?.bgm) && (meta.volumes?.bgm ?? 0) > 0;
  if (!hasBgm && !opts.forceSfx) {
    return {
      skippedDryVoice: true,
      maxEffectiveGain,
      baseSfxVolume: baseSfxVol,
      cues: [],
    };
  }

  const available = new Set(
    meta.media?.sfxAvailable && meta.media.sfxAvailable.length > 0
      ? meta.media.sfxAvailable
      : DEFAULT_AVAILABLE_SFX,
  );
  const pick = (preferred, fallback = 'pop') => {
    if (available.has(preferred)) return preferred;
    if (available.has(fallback)) return fallback;
    const first = available.values().next().value;
    return first || null;
  };

  const candidates = [];

  // 1. HookContextOverlay / StakesBadge entrance pop
  if (meta.stakesBadge?.text || meta.hookOverlay?.text) {
    const sfx = pick('pop', 'tick');
    if (sfx) {
      candidates.push({
        id: 'plan_hook_layer_pop',
        sfx,
        frame: 2,
        gain: clampGain(0.18, baseSfxVol, maxEffectiveGain),
        durationFrames: Math.round(fps * 0.45),
        label: 'hook_layer_entrance',
        priority: 3,
      });
    }
  }

  // 2. Scene cuts, mid-video re-hook & payoff accents
  const totalDurSec = Math.max(1, meta.durationSec || meta.totalFrames / fps);
  let rehookPlaced = false;

  shots.forEach((shot, idx) => {
    if (idx === 0) return;
    const explicit = typeof shot.props?.sfx === 'string' ? shot.props.sfx.toLowerCase().trim() : '';
    const beatUpper = String(shot.beat || '').toUpperCase();
    const isMidRehook =
      !rehookPlaced &&
      (beatUpper.includes('REHOOK') ||
        beatUpper.includes('TWIST') ||
        (shot.startSec >= totalDurSec * 0.35 && shot.startSec <= totalDurSec * 0.65));
    const isPayoff = idx === shots.length - 1 || shot.type === 'END_LOOP' || beatUpper.includes('PAYOFF');

    let desired = explicit || SHOT_TYPE_SFX[shot.type] || 'whoosh';
    let label = `cut_${shot.id}`;
    let targetLinear = 0.22;
    let priority = 2;

    if (isPayoff && !explicit) {
      desired = 'ding';
      label = `payoff_${shot.id}`;
      targetLinear = 0.23;
      priority = 3;
    } else if (isMidRehook && !explicit) {
      desired = 'slide';
      label = `mid_rehook_${shot.id}`;
      targetLinear = 0.24;
      priority = 3;
      rehookPlaced = true;
    }

    const sfx = pick(desired, 'whoosh');
    if (sfx) {
      candidates.push({
        id: `plan_${shot.id}_${sfx}`,
        sfx,
        frame: Math.max(0, shot.startFrame),
        gain: clampGain(targetLinear, baseSfxVol, maxEffectiveGain),
        durationFrames: Math.round(fps * 0.6),
        shotId: shot.id,
        label,
        priority,
      });
    }
  });

  // 3. Prosody punch-in emphasis ticks
  for (const [idx, marker] of (meta.punchInMarkers || []).entries()) {
    const sfx = pick('tick', 'click');
    if (sfx) {
      candidates.push({
        id: `plan_punch_${idx + 1}_${sfx}`,
        sfx,
        frame: Math.max(0, Math.round(marker.frame)),
        gain: clampGain(0.16, baseSfxVol, maxEffectiveGain),
        durationFrames: Math.round(fps * 0.35),
        label: `punch_in_${marker.triggerType || 'emphasis'}`,
        priority: 1,
      });
    }
  }

  candidates.sort((a, b) => a.frame - b.frame || b.priority - a.priority || a.id.localeCompare(b.id));

  const accepted = [];
  for (const cand of candidates) {
    if (cand.frame >= meta.totalFrames) continue;
    const prev = accepted[accepted.length - 1];
    if (prev && Math.abs(cand.frame - prev.frame) < minGapFrames) continue;
    const { priority: _p, ...cleanCue } = cand;
    accepted.push(cleanCue);
  }

  return {
    skippedDryVoice: false,
    maxEffectiveGain,
    baseSfxVolume: baseSfxVol,
    cues: accepted,
  };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!fs.existsSync(args.timeline)) {
    console.error(`[plan:sfx] Timeline not found: ${args.timeline}`);
    process.exit(1);
  }

  const raw = fs.readFileSync(args.timeline, 'utf8').replace(/^\uFEFF/, '');
  const timeline = JSON.parse(raw);
  const result = planEditorialSfx(timeline, args);

  // Preserve any manual non-plan_* cues and merge idempotently
  const manualCues = Array.isArray(timeline.sfxCues)
    ? timeline.sfxCues.filter((c) => typeof c?.id === 'string' && !c.id.startsWith('plan_'))
    : [];

  const merged = [...manualCues, ...result.cues].sort(
    (a, b) => a.frame - b.frame || String(a.id).localeCompare(String(b.id)),
  );

  const updated = {
    ...timeline,
    sfxCues: merged,
  };

  const summary = {
    timeline: path.relative(libRoot, args.timeline),
    out: path.relative(libRoot, args.out),
    dryRun: args.dryRun,
    skippedDryVoice: result.skippedDryVoice,
    maxEffectiveGain: Number(result.maxEffectiveGain.toFixed(4)),
    plannedCount: result.cues.length,
    manualPreservedCount: manualCues.length,
    totalSfxCues: merged.length,
    cues: result.cues,
  };

  if (!args.dryRun) {
    fs.mkdirSync(path.dirname(args.out), { recursive: true });
    fs.writeFileSync(args.out, JSON.stringify(updated, null, 2) + '\n', 'utf8');
  }

  if (args.json) {
    console.log(JSON.stringify(summary, null, 2));
  } else if (result.skippedDryVoice) {
    console.log(
      `[plan:sfx] Dry-voice mode preserved (BGM absent/muted; pass --force-sfx to override) | ${summary.totalSfxCues} cues`,
    );
  } else {
    console.log(
      `[plan:sfx] ${args.dryRun ? '(dry-run) ' : ''}${summary.out} | +${summary.plannedCount} planned SFX cues (<= -12 dB headroom under vocals, minGap=${args.minGapFrames}f)`,
    );
  }
}

main();
