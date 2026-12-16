import { Easing, interpolate, spring } from 'remotion';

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
