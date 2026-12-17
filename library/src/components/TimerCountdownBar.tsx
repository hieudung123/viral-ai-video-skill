import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface TimerCountdownBarProps {
  kicker?: string;
  headline?: string;
  targetSeconds?: number;
  finishSeconds?: number;
  doneBadge?: string;
  subtext?: string;
  accent?: string;
}

function formatClock(sec: number): string {
  const clamped = Math.max(0, sec);
  const mins = Math.floor(clamped / 60);
  const secs = Math.floor(clamped % 60);
  const hundredths = Math.floor((clamped - Math.floor(clamped)) * 100);
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}.${String(hundredths).padStart(2, '0')}`;
}

function formatShortClock(sec: number): string {
  const clamped = Math.max(0, Math.round(sec));
  const mins = Math.floor(clamped / 60);
  const secs = clamped % 60;
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

/**
 * High-urgency editorial live ticking real-time proof stopwatch + animated progress rail
 * (e.g., "00:18 / 00:30 · REAL-TIME AI RUN" with ticking 00:00.00 counter and pulsing LIVE dot)
 * strictly inside 9:16 and 16:9 safe zones.
 */
export const TimerCountdownBar: React.FC<TimerCountdownBarProps> = ({
  kicker = 'REAL-TIME AI RUN',
  headline = 'Drop Audio -> Clean 1-Page Brief',
  targetSeconds = 30,
  finishSeconds = 18,
  doneBadge = 'FINISHED IN 18.0s · 12s UNDER CAP',
  subtext = 'Unedited browser stopwatch from file drop to export.',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const safeTarget = Math.max(1, targetSeconds);
  const safeFinish = Math.max(0.5, Math.min(safeTarget, finishSeconds));

  // Animate stopwatch smoothly from 0 -> finishSeconds across frames 6..72
  const runStart = 6;
  const runEnd = Math.max(36, Math.min(durationInFrames - 32, Math.round(fps * 2.3)));
  const elapsed = interpolate(frame, [runStart, runEnd], [0, safeFinish], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.quad),
  });

  const fillPct = Math.min(100, (elapsed / safeTarget) * 100);
  const isFinished = frame >= runEnd;
  const donePop = isFinished ? snappyPop(frame - runEnd, fps, 0) : 0;
  const doneOp = isFinished ? fastOpacity(frame - runEnd, 0, 5) : 0;
  const livePulse = 0.45 + 0.55 * Math.sin(frame * 0.35);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '200px 132px 460px 56px' : '90px 140px 130px 140px',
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
          padding: isVertical ? '44px 40px' : '54px 64px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: isVertical ? 26 : 30,
        }}
      >
        {/* Top Live Status Header */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, flexWrap: 'wrap' }}>
          <span
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: 10,
              padding: '8px 20px',
              borderRadius: 999,
              backgroundColor: '#0F172A',
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: '#F8FAFC',
              letterSpacing: 0.6,
            }}
          >
            <span
              style={{
                width: 12,
                height: 12,
                borderRadius: '50%',
                backgroundColor: isFinished ? accent : '#EF4444',
                opacity: isFinished ? 1 : livePulse,
              }}
            />
            <span>{isFinished ? 'COMPLETE' : 'LIVE'} · {kicker}</span>
          </span>

          <span
            style={{
              padding: '7px 16px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.surfaceMuted,
              border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            {formatShortClock(elapsed)} / {formatShortClock(safeTarget)}
          </span>
        </div>

        {/* Headline */}
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 40 : 48,
            fontWeight: 800,
            lineHeight: 1.15,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {headline}
        </div>

        {/* Live Ticking Stopwatch Well */}
        <div
          style={{
            borderRadius: 24,
            backgroundColor: '#0F172A',
            border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: isVertical ? '36px 30px' : '42px 46px',
            display: 'flex',
            flexDirection: 'column',
            gap: 22,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', gap: 16 }}>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 84 : 104,
                fontWeight: 900,
                lineHeight: 1.0,
                letterSpacing: -2,
                color: isFinished ? accent : '#F8FAFC',
                fontVariantNumeric: 'tabular-nums',
              }}
            >
              {formatClock(elapsed)}
            </div>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 22 : 26,
                fontWeight: 800,
                color: '#94A3B8',
              }}
            >
              / {formatShortClock(safeTarget)}
            </div>
          </div>

          {/* Animated Progress Rail */}
          <div>
            <div
              style={{
                width: '100%',
                height: 22,
                borderRadius: 999,
                backgroundColor: 'rgba(248, 250, 252, 0.14)',
                border: '2px solid rgba(248, 250, 252, 0.28)',
                overflow: 'hidden',
              }}
            >
              <div
                style={{
                  width: `${Math.max(3, fillPct)}%`,
                  height: '100%',
                  backgroundColor: isFinished ? accent : '#38BDF8',
                  borderRadius: 999,
                }}
              />
            </div>
            <div
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                marginTop: 10,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 15,
                fontWeight: 700,
                color: '#94A3B8',
              }}
            >
              <span>00:00</span>
              <span>{formatShortClock(safeTarget / 3)}</span>
              <span>{formatShortClock((safeTarget * 2) / 3)}</span>
              <span>{formatShortClock(safeTarget)}</span>
            </div>
          </div>
        </div>

        {/* Completion Proof Pill + Subtext */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div
            style={{
              alignSelf: 'flex-start',
              opacity: doneOp,
              transform: `scale(${0.92 + donePop * 0.08})`,
              padding: '10px 22px',
              borderRadius: 999,
              backgroundColor: accent,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '4px 4px 0px rgba(24, 22, 17, 0.85)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 19,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            ✓ {doneBadge}
          </div>

          {subtext && (
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.caption,
                fontSize: isVertical ? 24 : 26,
                fontWeight: 600,
                color: EDITORIAL_COLORS.inkMuted,
              }}
            >
              {subtext}
            </div>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
