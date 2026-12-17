import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface NumberCounterCardProps {
  kicker?: string;
  headline?: string;
  fromValue?: number;
  toValue?: number;
  prefix?: string;
  suffix?: string;
  decimals?: number;
  beforeLabel?: string;
  afterLabel?: string;
  deltaBadge?: string;
  subtext?: string;
  accent?: string;
}

/**
 * Animated quantified before->after metric card (e.g. "$240/mo -> $0/mo" or "45 min -> 18 sec")
 * with cubic-eased live counter, editorial badge, and strict 9:16 / 16:9 safe-zone margins.
 */
export const NumberCounterCard: React.FC<NumberCounterCardProps> = ({
  kicker = 'QUANTIFIED PROOF',
  headline = 'Monthly AI Software Spend',
  fromValue = 240,
  toValue = 0,
  prefix = '$',
  suffix = '/mo',
  decimals = 0,
  beforeLabel = 'BEFORE · PAID STACK',
  afterLabel = 'AFTER · FREE WORKFLOW',
  deltaBadge = 'SAVES $2,880 / YEAR',
  subtext = 'Same output in 1 free browser tab — zero subscriptions.',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const countStart = 10;
  const countEnd = Math.max(24, Math.min(durationInFrames - 20, Math.round(fps * 1.9)));
  const progress = interpolate(frame, [countStart, countEnd], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  const currentVal = fromValue + (toValue - fromValue) * progress;
  const formattedCurrent = `${prefix}${currentVal.toFixed(decimals)}${suffix}`;
  const formattedFrom = `${prefix}${fromValue.toFixed(decimals)}${suffix}`;
  const deltaPop = snappyPop(Math.max(0, frame - Math.round(countEnd * 0.72)), fps, 0);
  const deltaOp = frame >= Math.round(countEnd * 0.72) ? fastOpacity(frame - Math.round(countEnd * 0.72), 0, 5) : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '210px 132px 460px 56px' : '96px 140px 130px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 900 : 1480,
          borderRadius: 32,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '46px 42px' : '56px 68px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: isVertical ? 26 : 30,
        }}
      >
        {/* Top kicker + before chip */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, flexWrap: 'wrap' }}>
          <span
            style={{
              padding: '8px 20px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightYellow,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 19,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {kicker}
          </span>
          <span
            style={{
              padding: '7px 16px',
              borderRadius: 999,
              backgroundColor: '#FFF1F2',
              border: '2px solid #FDA4AF',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 800,
              color: '#9F1239',
              textDecoration: 'line-through',
              textDecorationThickness: 2.5,
            }}
          >
            {beforeLabel}: {formattedFrom}
          </span>
        </div>

        {/* Headline */}
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 42 : 50,
            fontWeight: 800,
            lineHeight: 1.15,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {headline}
        </div>

        {/* Animated Hero Metric Box */}
        <div
          style={{
            borderRadius: 24,
            backgroundColor: '#ECFDF5',
            border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: isVertical ? '38px 30px' : '44px 48px',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            gap: 16,
          }}
        >
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              letterSpacing: 1,
              color: '#065F46',
            }}
          >
            {afterLabel}
          </span>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 114 : 132,
              fontWeight: 900,
              lineHeight: 1.0,
              letterSpacing: -2,
              color: '#064E3B',
              fontVariantNumeric: 'tabular-nums',
            }}
          >
            {formattedCurrent}
          </div>

          {/* Progress bar visual under counter */}
          <div
            style={{
              width: '100%',
              height: 14,
              borderRadius: 999,
              backgroundColor: 'rgba(6, 78, 59, 0.14)',
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              overflow: 'hidden',
              marginTop: 6,
            }}
          >
            <div
              style={{
                width: `${Math.max(4, Math.round(progress * 100))}%`,
                height: '100%',
                backgroundColor: accent,
                borderRadius: 999,
              }}
            />
          </div>

          {/* Quantified Delta Pill */}
          <div
            style={{
              marginTop: 8,
              opacity: deltaOp,
              transform: `scale(${0.9 + deltaPop * 0.1})`,
              padding: '10px 24px',
              borderRadius: 999,
              backgroundColor: accent,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '4px 4px 0px rgba(24, 22, 17, 0.85)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 21,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            ✓ {deltaBadge}
          </div>
        </div>

        {/* Subtext */}
        {subtext && (
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: isVertical ? 26 : 28,
              fontWeight: 600,
              lineHeight: 1.35,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            {subtext}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
