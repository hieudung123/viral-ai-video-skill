import { staticFile } from 'remotion';
import type { ShotItem, TimelineData, TimelineMeta } from './types';

export function asStr(v: unknown, fallback?: string): string | undefined {
  if (typeof v === 'string') return v;
  if (typeof v === 'number') return String(v);
  return fallback;
}

export function asNum(v: unknown, fallback?: number): number | undefined {
  if (typeof v === 'number' && !Number.isNaN(v)) return v;
  if (typeof v === 'string' && v.trim() !== '' && !Number.isNaN(Number(v))) return Number(v);
  return fallback;
}

export function asBool(v: unknown, fallback = false): boolean {
  if (v === true || v === 'true') return true;
  if (v === false || v === 'false') return false;
  return fallback;
}

export function resolveMediaSrc(
  meta: TimelineMeta,
  requested?: string,
  fallbackFile?: string | null,
): { src: string | null; fileName: string | null } {
  const fileName =
    requested && meta.media.available[requested]
      ? requested
      : fallbackFile && meta.media.available[fallbackFile]
        ? fallbackFile
        : null;
  if (!fileName) return { src: null, fileName: null };
  return { src: staticFile(meta.media.available[fileName]), fileName };
}

export function safeVideoStartFrame(
  meta: TimelineMeta,
  fileName: string | null,
  desiredStartFrame: number,
  shotDurationFrames: number,
  fps: number,
  wrap = false,
): number {
  const durSec = fileName ? meta.media.durationsSec?.[fileName] : undefined;
  if (!durSec || durSec <= 0) return Math.max(0, desiredStartFrame);
  const totalClipFrames = Math.max(1, Math.floor((durSec - 0.2) * fps));
  const maxStart = Math.max(0, totalClipFrames - shotDurationFrames - 4);
  if (maxStart <= 0) return 0;
  if (wrap) {
    return ((desiredStartFrame % maxStart) + maxStart) % maxStart;
  }
  return Math.max(0, Math.min(desiredStartFrame, maxStart));
}

export function getActiveShotAtFrame(timeline: TimelineData, frame: number): ShotItem | null {
  return (
    timeline.shots.find((s) => frame >= s.startFrame && frame < s.endFrame) ||
    timeline.shots[timeline.shots.length - 1] ||
    null
  );
}

/**
 * Prosody-aware cut timing helper: returns frame indices for visual cuts,
 * guaranteeing a minimum hold floor (default 1.2s) to prevent jarring sub-1s flashes.
 */
export function computeProsodyCutFrames(shots: ShotItem[], fps: number, minHoldSec = 1.2): number[] {
  const minFrames = Math.round(minHoldSec * fps);
  const cuts: number[] = [];
  for (let i = 1; i < shots.length; i++) {
    const f = shots[i].startFrame;
    if (cuts.length === 0 || f - cuts[cuts.length - 1] >= minFrames) {
      cuts.push(f);
    }
  }
  return cuts;
}
