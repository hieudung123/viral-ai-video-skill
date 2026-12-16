import { Easing, interpolate, spring } from 'remotion';
import type { PunchInMarker } from './types';

export const SPRING_CONFIGS = {
  editorial: { damping: 16, stiffness: 240, mass: 0.75 },
  snappy: { damping: 14, stiffness: 300, mass: 0.65 },
  gentle: { damping: 22, stiffness: 150, mass: 0.9 },
} as const;

export function editorialSpring(frame: number, fps: number, delayFrames = 0): number {
  return spring({
    frame: Math.max(0, frame - delayFrames),
    fps,
    config: SPRING_CONFIGS.editorial,
  });
}

export function snappyPop(frame: number, fps: number, delayFrames = 0): number {
  return spring({
    frame: Math.max(0, frame - delayFrames),
    fps,
    config: SPRING_CONFIGS.snappy,
  });
}

/**
 * Crisp 4-frame opacity entrance (eliminates washed-out ghost frames mid-transition).
 */
export function fastOpacity(frame: number, delayFrames = 0, durationFrames = 4): number {
  return interpolate(frame, [delayFrames, delayFrames + Math.max(1, durationFrames)], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
}

export function calmPulloutScale(frame: number, durationFrames: number, from = 1.05, to = 1.0): number {
  return interpolate(frame, [0, Math.max(1, durationFrames)], [from, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
}

export function subtleZoomScale(frame: number, durationFrames: number, from = 1.0, to = 1.03): number {
  return interpolate(frame, [0, Math.max(1, durationFrames)], [from, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
}

export function slideInOffset(frame: number, fps: number, distancePx = 28, delayFrames = 0): number {
  const prog = snappyPop(frame, fps, delayFrames);
  return interpolate(prog, [0, 1], [distancePx, 0]);
}

export function parseZoomTarget(zoomStr?: string): number {
  if (!zoomStr) return 1.0;
  const m = String(zoomStr).match(/(\d+(?:\.\d+)?)\s*x/i);
  if (!m) return 1.0;
  const val = Number(m[1]);
  if (Number.isNaN(val) || val <= 1.0) return 1.0;
  return Math.min(1.25, val);
}

/**
 * Prosody-triggered damped spring zoom pulse (`1.0x -> targetScale`, e.g. `1.15x`)
 * driven by `meta.punchInMarkers` injected via `npm run apply:cuts`.
 * Strictly returns `1.0` (no-op) when `markers` is empty or undefined.
 */
export function punchInSpringScale(
  absFrame: number,
  fps: number,
  markers?: PunchInMarker[],
  holdSec = 1.6,
): number {
  if (!markers || markers.length === 0) return 1.0;
  const holdFrames = Math.max(16, Math.round(holdSec * fps));
  const releaseFrames = Math.max(8, Math.round(0.33 * fps));

  for (const marker of markers) {
    const target = parseZoomTarget(marker.zoom);
    if (target <= 1.001) continue;
    const local = absFrame - marker.frame;
    if (local < 0 || local >= holdFrames) continue;

    const enterProg = spring({
      frame: local,
      fps,
      config: SPRING_CONFIGS.editorial,
    });
    const exitStart = holdFrames - releaseFrames;
    const exitMult =
      local >= exitStart
        ? interpolate(local, [exitStart, holdFrames], [1, 0], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
            easing: Easing.out(Easing.cubic),
          })
        : 1.0;

    return 1.0 + (target - 1.0) * enterProg * exitMult;
  }

  return 1.0;
}
