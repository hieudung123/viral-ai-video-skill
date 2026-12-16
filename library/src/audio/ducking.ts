import { interpolate } from 'remotion';

export interface DuckingEnvelopeOptions {
  baseVolume: number;
  duckedRatio?: number;
  totalFrames: number;
  fps: number;
  fadeInSec?: number;
  fadeOutSec?: number;
  speechWindows?: Array<{ startFrame: number; endFrame: number }>;
}

/**
 * Computes frame-accurate BGM volume with smooth fade-in, fade-out,
 * and automatic ducking whenever voice speech windows are active.
 */
export function evaluateDuckingVolume(frame: number, opts: DuckingEnvelopeOptions): number {
  const {
    baseVolume,
    duckedRatio = 0.65,
    totalFrames,
    fps,
    fadeInSec = 0.25,
    fadeOutSec = 0.7,
    speechWindows = [],
  } = opts;

  const fadeInFrames = Math.max(1, Math.round(fadeInSec * fps));
  const fadeOutFrames = Math.max(1, Math.round(fadeOutSec * fps));
  const fadeOutStart = Math.max(0, totalFrames - fadeOutFrames);

  const fadeIn = interpolate(frame, [0, fadeInFrames], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [fadeOutStart, Math.max(fadeOutStart + 1, totalFrames)], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  let duckMult = 1.0;
  if (speechWindows.length > 0) {
    const inSpeech = speechWindows.some((w) => frame >= w.startFrame && frame <= w.endFrame);
    if (inSpeech) {
      duckMult = duckedRatio;
    }
  }

  return Math.max(0, baseVolume * fadeIn * fadeOut * duckMult);
}
