import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface StakesBadgeProps {
  text: string;
  accent?: string;
}

/**
 * Compact open-loop stakes / progress pill (top-left safe zone x=48px, y=120px)
 * with subtle entrance spring and zero collision with captions or right-rail buttons.
 */
export const StakesBadge: React.FC<StakesBadgeProps> = ({
  text,
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const pop = snappyPop(frame, fps, 2);
  const opacity = fastOpacity(frame, 1, 4);
  const isVertical = height >= width;
  const dotPulse = 0.65 + 0.35 * Math.sin(frame * 0.25);

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 65 }}>
      <div
        style={{
          position: 'absolute',
          left: isVertical ? 48 : 64,
          top: isVertical ? 120 : 34,
          opacity,
          transform: `translateY(${(1 - pop) * -10}px) scale(${0.94 + pop * 0.06})`,
        }}
      >
        <div
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: 10,
            padding: '9px 18px',
            borderRadius: 999,
            backgroundColor: 'rgba(15, 23, 42, 0.92)',
            border: '2px solid rgba(255, 255, 255, 0.22)',
            boxShadow: '0 8px 20px rgba(15, 23, 42, 0.28)',
          }}
        >
          <span
            style={{
              width: 11,
              height: 11,
              borderRadius: '50%',
              backgroundColor: accent,
              opacity: dotPulse,
              flexShrink: 0,
            }}
          />
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 19,
              fontWeight: 800,
              letterSpacing: 0.6,
              color: '#F8FAFC',
              whiteSpace: 'nowrap',
            }}
          >
            {text}
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
