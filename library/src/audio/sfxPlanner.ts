import type { SfxCue, ShotItem, TimelineData } from '../core/types';

export interface SfxPlanOptions {
  /** Force SFX placement even when BGM is absent/muted (dry-voice mode). */
  forceSfx?: boolean;
  /** Maximum effective linear gain relative to 1.0 unity vocals (0.25 = -12.04 dB). */
  maxEffectiveGain?: number;
  /** Minimum frames between adjacent SFX cues to prevent stacking/clipping. */
  minGapFrames?: number;
}

export interface SfxPlanResult {
  skippedDryVoice: boolean;
  maxEffectiveGain: number;
  baseSfxVolume: number;
  cues: SfxCue[];
}

const DEFAULT_AVAILABLE_SFX = ['pop', 'click', 'ding', 'whoosh', 'highlight', 'slide', 'tick'];

const SHOT_TYPE_SFX: Record<string, string> = {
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

function clampGain(targetLinear: number, baseSfxVol: number, maxEffectiveGain: number): number {
  const cappedLinear = Math.min(targetLinear, maxEffectiveGain);
  const safeBase = Math.max(0.05, baseSfxVol);
  return Number(Math.min(1.0, Math.max(0.05, cappedLinear / safeBase)).toFixed(3));
}

/**
 * Pure, deterministic, idempotent editorial SFX planner.
 * - Preserves pure dry-voice mode when BGM is absent/muted unless `forceSfx` is true.
 * - Enforces strict <= -12 dB (linear <= 0.25) headroom under unity vocals.
 * - Enforces a minimum inter-cue gap so overlapping SFX never sum/clip.
 */
export function planEditorialSfx(timeline: TimelineData, options: SfxPlanOptions = {}): SfxPlanResult {
  const { meta, shots } = timeline;
  const forceSfx = Boolean(options.forceSfx);
  const maxEffectiveGain = Math.min(0.25, Math.max(0.05, options.maxEffectiveGain ?? 0.25));
  const minGapFrames = Math.max(4, Math.round(options.minGapFrames ?? 8));
  const baseSfxVol = meta.volumes?.sfx ?? 0.35;
  const fps = Math.max(1, meta.fps || 30);

  const hasBgm = Boolean(meta.media?.bgm) && (meta.volumes?.bgm ?? 0) > 0;
  if (!hasBgm && !forceSfx) {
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
  const pick = (preferred: string, fallback = 'pop'): string | null => {
    if (available.has(preferred)) return preferred;
    if (available.has(fallback)) return fallback;
    const first = available.values().next().value;
    return first || null;
  };

  const candidates: Array<SfxCue & { priority: number }> = [];

  // 1. HookContextOverlay / StakesBadge entrance pop (priority 3)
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

  // 2. Scene-cut transitions & explicit shot SFX (priority 2)
  const totalDurSec = Math.max(1, meta.durationSec || meta.totalFrames / fps);
  let rehookPlaced = false;

  shots.forEach((shot: ShotItem, idx: number) => {
    if (idx === 0) return;
    const explicit = typeof shot.props?.sfx === 'string' ? shot.props.sfx.toLowerCase().trim() : '';
    const isMidRehook =
      !rehookPlaced &&
      (shot.beat?.toUpperCase().includes('REHOOK') ||
        shot.beat?.toUpperCase().includes('TWIST') ||
        (shot.startSec >= totalDurSec * 0.35 && shot.startSec <= totalDurSec * 0.65));
    const isPayoff =
      idx === shots.length - 1 ||
      shot.type === 'END_LOOP' ||
      shot.beat?.toUpperCase().includes('PAYOFF');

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

  // 3. Prosody punch-in accents (priority 1, subtle -15 dB tick)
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

  // Deterministic sort by frame asc, then priority desc, then id asc
  candidates.sort((a, b) => a.frame - b.frame || b.priority - a.priority || a.id.localeCompare(b.id));

  // Enforce non-stacking minimum gap between cues
  const accepted: SfxCue[] = [];
  for (const cand of candidates) {
    if (cand.frame >= meta.totalFrames) continue;
    const prev = accepted[accepted.length - 1];
    if (prev && Math.abs(cand.frame - prev.frame) < minGapFrames) {
      continue;
    }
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
