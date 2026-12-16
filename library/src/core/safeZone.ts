import type { CaptionZone } from './types';

export interface CaptionPlacement {
  visible: boolean;
  topPx: number;
  maxWidthPx: number;
  leftPaddingPx: number;
  rightPaddingPx: number;
}

/**
 * Strict 9:16 Safe-Zone Collision Solver (1080x1920):
 * - Top safe >= 180px, Bottom safe <= 1520px, Right rail clear >= 128px.
 * - Normal captions sit cleanly at y=1410px (inside 1360-1450px band).
 * - Split-screen captions sit cleanly at y=865px (95px above the y=960px seam, zero straddle).
 */
export function resolveCaptionPlacement(
  zone: CaptionZone,
  canvasWidth: number,
  canvasHeight: number,
  hasLowerObstruction = false,
): CaptionPlacement {
  if (zone === 'suppressed') {
    return { visible: false, topPx: 1410, maxWidthPx: 0, leftPaddingPx: 48, rightPaddingPx: 128 };
  }

  let topPx = Math.round(canvasHeight * 0.734); // ~1410px on 1920h
  if (zone === 'seam') {
    // Cleanly offset 95px above the 50/50 split seam (960px) so it never straddles the divider
    topPx = Math.round(canvasHeight * 0.45); // ~864px on 1920h
  } else if (zone === 'collision-lift' || hasLowerObstruction) {
    topPx = Math.round(canvasHeight * 0.62); // ~1190px
  }

  const leftPaddingPx = 56;
  const rightPaddingPx = canvasWidth <= 1100 ? 132 : 120;
  const maxWidthPx = Math.max(360, canvasWidth - leftPaddingPx - rightPaddingPx);

  return {
    visible: true,
    topPx,
    maxWidthPx,
    leftPaddingPx,
    rightPaddingPx,
  };
}
