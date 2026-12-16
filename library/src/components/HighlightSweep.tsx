import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface HighlightSweepProps {
  sourceLabel?: string;
  headline: string;
  highlightPhrase: string;
  accentColor?: string;
}

export const HighlightSweep: React.FC<HighlightSweepProps> = ({
  sourceLabel = 'VERIFIED RECEIPT',
  headline,
  highlightPhrase,
  accentColor = EDITORIAL_COLORS.highlightYellow,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cardEnter = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const sweepPct = interpolate(frame, [Math.round(fps * 0.12), Math.round(fps * 0.55)], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  const idx = headline.toLowerCase().indexOf(highlightPhrase.toLowerCase());
  const before = idx >= 0 ? headline.slice(0, idx) : headline;
  const target = idx >= 0 ? headline.slice(idx, idx + highlightPhrase.length) : highlightPhrase;
  const after = idx >= 0 ? headline.slice(idx + highlightPhrase.length) : '';

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        padding: '190px 132px 460px 56px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
      }}
    >
      <div
        style={{
          width: '100%',
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          borderRadius: 30,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.92)',
          overflow: 'hidden',
          transform: `translateY(${(1 - cardEnter) * 20}px)`,
          opacity: op,
        }}
      >
        {/* Editorial header bar */}
        <div
          style={{
            backgroundColor: EDITORIAL_COLORS.surfaceMuted,
            borderBottom: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: '20px 44px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 22,
              fontWeight: 700,
              letterSpacing: 1.5,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {sourceLabel}
          </span>
          <span
            style={{
              padding: '6px 16px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightMint,
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            KEY TAKEAWAY
          </span>
        </div>

        {/* Highlighted statement */}
        <div
          style={{
            padding: '52px 44px',
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 54,
            fontWeight: 800,
            lineHeight: 1.32,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {before}
          <span
            style={{
              backgroundImage: `linear-gradient(90deg, ${accentColor} ${sweepPct}%, transparent ${sweepPct}%)`,
              padding: after && /^[.,!?;:]/.test(after) ? '2px 0px 2px 6px' : '2px 6px',
              borderRadius: 6,
              boxDecorationBreak: 'clone',
            }}
          >
            {target}
          </span>
          {after}
        </div>
      </div>
    </AbsoluteFill>
  );
};
