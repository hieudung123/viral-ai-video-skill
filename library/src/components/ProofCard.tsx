import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, PASTEL_SWATCHES, fastOpacity, snappyPop } from '../core';

export interface ProofCardProps {
  kicker?: string;
  metric: string;
  title: string;
  subtitle?: string;
  bar1Label?: string;
  bar1Val?: string;
  bar2Label?: string;
  bar2Val?: string;
  accentIndex?: number;
}

export const ProofCard: React.FC<ProofCardProps> = ({
  kicker = 'PROOF POINT',
  metric,
  title,
  subtitle,
  bar1Label = 'MANUAL NOTES',
  bar1Val = '~25 MIN',
  bar2Label = 'AI WORKFLOW',
  bar2Val,
  accentIndex = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const barPct = interpolate(frame, [4, 20], [10, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const swatch = PASTEL_SWATCHES[accentIndex % PASTEL_SWATCHES.length];

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '190px 132px 540px 56px',
      }}
    >
      <div
        style={{
          width: '100%',
          borderRadius: 32,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.92)',
          padding: '52px 48px',
          transform: `scale(${0.92 + pop * 0.08})`,
          opacity: op,
        }}
      >
        <div
          style={{
            display: 'inline-block',
            padding: '8px 22px',
            borderRadius: 999,
            backgroundColor: swatch,
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 22,
            fontWeight: 700,
            color: EDITORIAL_COLORS.ink,
            marginBottom: 24,
          }}
        >
          {kicker}
        </div>
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.extended,
            fontSize: 122,
            fontWeight: 800,
            lineHeight: 1.0,
            color: EDITORIAL_COLORS.ink,
            marginBottom: 24,
            letterSpacing: '-0.03em',
          }}
        >
          {metric}
        </div>
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 42,
            fontWeight: 800,
            color: EDITORIAL_COLORS.ink,
            lineHeight: 1.22,
          }}
        >
          {title}
        </div>

        {/* Speed comparison visual bar */}
        <div style={{ marginTop: 32, display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: EDITORIAL_FONTS.mono, fontSize: 19, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted, marginBottom: 6 }}>
              <span>{bar1Label}</span>
              <span>{bar1Val}</span>
            </div>
            <div style={{ height: 18, borderRadius: 999, backgroundColor: '#E5E7EB', overflow: 'hidden' }}>
              <div style={{ width: `${barPct}%`, height: '100%', backgroundColor: '#9CA3AF' }} />
            </div>
          </div>
          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: EDITORIAL_FONTS.mono, fontSize: 19, fontWeight: 700, color: '#059669', marginBottom: 6 }}>
              <span>{bar2Label}</span>
              <span>{(bar2Val || metric).toUpperCase()}</span>
            </div>
            <div style={{ height: 18, borderRadius: 999, backgroundColor: '#D1FAE5', overflow: 'hidden' }}>
              <div style={{ width: `${Math.max(12, barPct * 0.14)}%`, height: '100%', backgroundColor: '#10B981' }} />
            </div>
          </div>
        </div>

        {subtitle && (
          <div
            style={{
              marginTop: 24,
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: 26,
              color: EDITORIAL_COLORS.inkMuted,
              lineHeight: 1.4,
            }}
          >
            {subtitle}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
