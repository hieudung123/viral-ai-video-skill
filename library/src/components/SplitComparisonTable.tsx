import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ComparisonRow {
  feature: string;
  leftText: string;
  rightText: string;
  leftWin?: boolean;
  rightWin?: boolean;
}

export interface SplitComparisonTableProps {
  kicker?: string;
  headline?: string;
  leftHeader?: string;
  rightHeader?: string;
  rows?: ComparisonRow[];
  winnerSide?: 'left' | 'right';
  winnerLabel?: string;
  accent?: string;
}

const DEFAULT_ROWS: ComparisonRow[] = [
  { feature: 'COST', leftText: '$29 / month', rightText: '$0 forever', leftWin: false, rightWin: true },
  { feature: 'SETUP', leftText: 'Install + card', rightText: '1 browser tab', leftWin: false, rightWin: true },
  { feature: 'SPEED', leftText: '12 min manual', rightText: '18 sec auto', leftWin: false, rightWin: true },
  { feature: 'EXPORT', leftText: 'Watermarked', rightText: 'Clean 1-click', leftWin: false, rightWin: true },
];

/**
 * Editorial 2-column side-by-side comparison card (e.g., "$29/MO PAID APP" vs "FREE AI TOOL")
 * with staggered row-by-row emerald ✓ / rose ✕ reveals and a pop-in "★ WINNER" badge
 * strictly inside 9:16 and 16:9 safe zones.
 */
export const SplitComparisonTable: React.FC<SplitComparisonTableProps> = ({
  kicker = 'SIDE-BY-SIDE TEST',
  headline = 'Free Browser AI vs $29/mo Paid App',
  leftHeader = '$29/MO PAID APP',
  rightHeader = 'FREE AI TOOL',
  rows = DEFAULT_ROWS,
  winnerSide = 'right',
  winnerLabel = '★ WINNER',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const rowStartBase = 12;
  const rowStagger = 11;
  const winnerFrame = rowStartBase + rows.length * rowStagger + 4;
  const winnerPop = frame >= winnerFrame ? snappyPop(frame - winnerFrame, fps, 0) : 0;
  const winnerOp = frame >= winnerFrame ? fastOpacity(frame - winnerFrame, 0, 5) : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '195px 132px 460px 56px' : '84px 130px 130px 130px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 900 : 1520,
          borderRadius: 32,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '40px 34px' : '48px 56px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: 22,
        }}
      >
        {/* Top Kicker & Headline */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
          <span
            style={{
              alignSelf: 'flex-start',
              padding: '7px 18px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightYellow,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {kicker}
          </span>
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
        </div>

        {/* Column Headers */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, position: 'relative' }}>
          {/* Left Column Header */}
          <div
            style={{
              position: 'relative',
              padding: '18px 18px',
              borderRadius: 18,
              backgroundColor: winnerSide === 'left' ? '#ECFDF5' : '#FFF1F2',
              border: `2.5px solid ${winnerSide === 'left' ? EDITORIAL_COLORS.borderInk : '#FDA4AF'}`,
              textAlign: 'center',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 19 : 22,
              fontWeight: 800,
              color: winnerSide === 'left' ? '#064E3B' : '#9F1239',
            }}
          >
            {leftHeader}
            {winnerSide === 'left' && (
              <div
                style={{
                  position: 'absolute',
                  top: -18,
                  right: 12,
                  opacity: winnerOp,
                  transform: `scale(${0.86 + winnerPop * 0.14})`,
                  padding: '5px 14px',
                  borderRadius: 999,
                  backgroundColor: '#FDE047',
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  boxShadow: '3px 3px 0px rgba(24, 22, 17, 0.85)',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 15,
                  fontWeight: 800,
                  color: EDITORIAL_COLORS.ink,
                }}
              >
                {winnerLabel}
              </div>
            )}
          </div>

          {/* Right Column Header */}
          <div
            style={{
              position: 'relative',
              padding: '18px 18px',
              borderRadius: 18,
              backgroundColor: winnerSide === 'right' ? '#ECFDF5' : '#FFF1F2',
              border: `2.5px solid ${winnerSide === 'right' ? EDITORIAL_COLORS.borderInk : '#FDA4AF'}`,
              textAlign: 'center',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 19 : 22,
              fontWeight: 800,
              color: winnerSide === 'right' ? '#064E3B' : '#9F1239',
            }}
          >
            {rightHeader}
            {winnerSide === 'right' && (
              <div
                style={{
                  position: 'absolute',
                  top: -18,
                  right: 12,
                  opacity: winnerOp,
                  transform: `scale(${0.86 + winnerPop * 0.14})`,
                  padding: '5px 14px',
                  borderRadius: 999,
                  backgroundColor: '#FDE047',
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  boxShadow: '3px 3px 0px rgba(24, 22, 17, 0.85)',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 15,
                  fontWeight: 800,
                  color: EDITORIAL_COLORS.ink,
                }}
              >
                {winnerLabel}
              </div>
            )}
          </div>
        </div>

        {/* Staggered Row-by-Row Reveals */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {rows.map((row, idx) => {
            const rf = rowStartBase + idx * rowStagger;
            const local = Math.max(0, frame - rf);
            const rPop = frame >= rf ? snappyPop(local, fps, 0) : 0;
            const rOp = frame >= rf ? fastOpacity(local, 0, 4) : 0;

            return (
              <div
                key={row.feature}
                style={{
                  display: 'grid',
                  gridTemplateColumns: '1fr 1fr',
                  gap: 16,
                  opacity: rOp,
                  transform: `translateY(${(1 - rPop) * 12}px)`,
                }}
              >
                {/* Left cell */}
                <div
                  style={{
                    padding: isVertical ? '16px 18px' : '18px 24px',
                    borderRadius: 16,
                    backgroundColor: row.leftWin ? '#ECFDF5' : '#F8FAFC',
                    border: `2px solid ${row.leftWin ? EDITORIAL_COLORS.borderInk : '#E2E8F0'}`,
                    display: 'flex',
                    alignItems: 'center',
                    gap: 12,
                  }}
                >
                  <span
                    style={{
                      width: 30,
                      height: 30,
                      borderRadius: '50%',
                      backgroundColor: row.leftWin ? accent : '#FFE4E6',
                      border: `2px solid ${row.leftWin ? EDITORIAL_COLORS.borderInk : '#FDA4AF'}`,
                      display: 'inline-flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 16,
                      fontWeight: 800,
                      color: row.leftWin ? '#064E3B' : '#BE123C',
                      flexShrink: 0,
                    }}
                  >
                    {row.leftWin ? '✓' : '✕'}
                  </span>
                  <div>
                    <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 13, fontWeight: 800, color: EDITORIAL_COLORS.inkMuted }}>
                      {row.feature}
                    </div>
                    <div
                      style={{
                        fontFamily: EDITORIAL_FONTS.display,
                        fontSize: isVertical ? 23 : 26,
                        fontWeight: 700,
                        color: row.leftWin ? EDITORIAL_COLORS.ink : '#64748B',
                      }}
                    >
                      {row.leftText}
                    </div>
                  </div>
                </div>

                {/* Right cell */}
                <div
                  style={{
                    padding: isVertical ? '16px 18px' : '18px 24px',
                    borderRadius: 16,
                    backgroundColor: row.rightWin ? '#ECFDF5' : '#F8FAFC',
                    border: `2.5px solid ${row.rightWin ? EDITORIAL_COLORS.borderInk : '#E2E8F0'}`,
                    boxShadow: row.rightWin ? '4px 4px 0px rgba(6, 78, 59, 0.14)' : 'none',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 12,
                  }}
                >
                  <span
                    style={{
                      width: 30,
                      height: 30,
                      borderRadius: '50%',
                      backgroundColor: row.rightWin ? accent : '#FFE4E6',
                      border: `2px solid ${row.rightWin ? EDITORIAL_COLORS.borderInk : '#FDA4AF'}`,
                      display: 'inline-flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 16,
                      fontWeight: 800,
                      color: row.rightWin ? '#064E3B' : '#BE123C',
                      flexShrink: 0,
                    }}
                  >
                    {row.rightWin ? '✓' : '✕'}
                  </span>
                  <div>
                    <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 13, fontWeight: 800, color: '#065F46' }}>
                      {row.feature}
                    </div>
                    <div
                      style={{
                        fontFamily: EDITORIAL_FONTS.display,
                        fontSize: isVertical ? 23 : 26,
                        fontWeight: 800,
                        color: row.rightWin ? '#064E3B' : '#64748B',
                      }}
                    >
                      {row.rightText}
                    </div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};
