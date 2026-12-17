import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface HookContextOverlayProps {
  text: string;
  kicker?: string;
  durationSec?: number;
}

/**
 * Upper-third 3-Layer Hook Context Reframe Badge (y = 14%-18%, strictly clear of
 * YouTube Shorts & Instagram Reels top/right UI safe zones).
 * Active during 0..durationSec (default 3.5s) to synchronize Visual + Text + Spoken hooks.
 */
export const HookContextOverlay: React.FC<HookContextOverlayProps> = ({
  text,
  kicker = 'CONTEXT',
  durationSec = 3.5,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const totalFrames = Math.max(15, Math.round(durationSec * fps));
  if (frame >= totalFrames) return null;

  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const fadeIn = fastOpacity(frame, 0, 4);
  const fadeOut = interpolate(frame, [Math.max(6, totalFrames - 8), totalFrames], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const opacity = fadeIn * fadeOut;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 60 }}>
      <div
        style={{
          position: 'absolute',
          top: isVertical ? Math.round(height * 0.132) : 32,
          left: isVertical ? 56 : 72,
          right: isVertical ? 132 : 72,
          display: 'flex',
          justifyContent: 'center',
          opacity,
          transform: `translateY(${(1 - pop) * -14}px) scale(${0.95 + pop * 0.05})`,
        }}
      >
        <div
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: 14,
            padding: '12px 24px',
            borderRadius: 16,
            backgroundColor: 'rgba(255, 255, 255, 0.96)',
            border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '6px 6px 0px rgba(24, 22, 17, 0.88)',
            maxWidth: '100%',
          }}
        >
          {kicker && (
            <span
              style={{
                padding: '4px 12px',
                borderRadius: 8,
                backgroundColor: EDITORIAL_COLORS.highlightYellow,
                border: `1.5px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
                flexShrink: 0,
              }}
            >
              {kicker}
            </span>
          )}
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 26 : 24,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
              lineHeight: 1.2,
              whiteSpace: 'nowrap',
              overflow: 'hidden',
              textOverflow: 'ellipsis',
            }}
          >
            {text}
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
