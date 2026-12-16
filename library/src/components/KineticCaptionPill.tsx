import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, resolveCaptionPlacement } from '../core';
import type { CaptionCue } from '../core';

export interface KineticCaptionPillProps {
  captions: CaptionCue[];
  hasLowerObstruction?: boolean;
}

/**
 * Crisp high-contrast editorial caption pill with active-word emphasis.
 * Enforces strict 9:16 safe zones (top >= 180px, bottom <= 1520px, right >= 132px).
 */
export const KineticCaptionPill: React.FC<KineticCaptionPillProps> = ({
  captions,
  hasLowerObstruction = false,
}) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();

  const active = captions.find((c) => frame >= c.startFrame && frame < c.endFrame);
  if (!active) return null;

  const placement = resolveCaptionPlacement(active.zone, width, height, hasLowerObstruction);
  if (!placement.visible) return null;

  const words = active.text.split(/\s+/).filter(Boolean);
  const dur = Math.max(1, active.endFrame - active.startFrame);
  const progress = Math.min(0.999, Math.max(0, (frame - active.startFrame) / dur));
  const activeWordIdx = Math.min(words.length - 1, Math.floor(progress * words.length));

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 50 }}>
      <div
        style={{
          position: 'absolute',
          top: placement.topPx,
          left: placement.leftPaddingPx,
          right: placement.rightPaddingPx,
          display: 'flex',
          justifyContent: 'center',
          transform: 'translateY(-50%)',
        }}
      >
        <div
          style={{
            maxWidth: placement.maxWidthPx,
            padding: '12px 28px',
            borderRadius: 14,
            backgroundColor: 'rgba(15, 23, 42, 0.92)',
            border: '2px solid rgba(255, 255, 255, 0.22)',
            boxShadow: '0 10px 28px rgba(15, 23, 42, 0.35)',
            fontFamily: EDITORIAL_FONTS.caption,
            fontSize: 46,
            fontWeight: 700,
            lineHeight: 1.2,
            color: EDITORIAL_COLORS.captionText,
            textAlign: 'center',
            letterSpacing: '-0.01em',
          }}
        >
          {words.map((w, idx) => (
            <span
              key={`${idx}-${w}`}
              style={{
                color: idx === activeWordIdx ? '#FDE047' : '#FFFFFF',
                marginRight: idx < words.length - 1 ? 10 : 0,
              }}
            >
              {w}
            </span>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};
