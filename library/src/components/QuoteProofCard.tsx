import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface QuoteProofCardProps {
  sourceBadge?: string;
  sourceMeta?: string;
  quote?: string;
  highlight?: string;
  statChip?: string;
  attribution?: string;
  accent?: string;
}

/**
 * High-contrast editorial social-proof / stat / news-clip highlight card with
 * animated yellow highlighter sweep, verified-source badge, and spring pop-in
 * strictly inside 9:16 and 16:9 safe zones.
 */
export const QuoteProofCard: React.FC<QuoteProofCardProps> = ({
  sourceBadge = 'VERIFIED BENCHMARK',
  sourceMeta = 'FIELD STUDY · 2026',
  quote = 'Replacing three paid single-purpose apps with one free browser AI workflow saves 4.5 hours every week with zero setup.',
  highlight = 'saves 4.5 hours every week',
  statChip = '4.5 HRS / WK SAVED',
  attribution = 'Everyday Productivity Workflow Audit',
  accent = EDITORIAL_COLORS.highlightYellow,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  // Smooth highlighter sweep across the key phrase (frames 12..46)
  const sweepPct = interpolate(frame, [12, 46], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  const statDelay = 32;
  const statLocal = Math.max(0, frame - statDelay);
  const statPop = frame >= statDelay ? snappyPop(statLocal, fps, 0) : 0;
  const statOp = frame >= statDelay ? fastOpacity(statLocal, 0, 5) : 0;

  // Split quote cleanly around highlight substring (case-insensitive)
  let beforeText = quote;
  let matchText = '';
  let afterText = '';
  if (highlight) {
    const idx = quote.toLowerCase().indexOf(highlight.toLowerCase());
    if (idx !== -1) {
      beforeText = quote.slice(0, idx);
      matchText = quote.slice(idx, idx + highlight.length);
      afterText = quote.slice(idx + highlight.length);
    }
  }

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '200px 132px 460px 56px' : '96px 140px 140px 140px',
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
          padding: isVertical ? '44px 42px' : '56px 68px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: isVertical ? 26 : 30,
        }}
      >
        {/* Top Source Verification Bar */}
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 12,
            flexWrap: 'wrap',
            paddingBottom: 20,
            borderBottom: `2px solid ${EDITORIAL_COLORS.gridLine}`,
          }}
        >
          <span
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: 8,
              padding: '8px 20px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.accentMint,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            <span>✓</span>
            <span>{sourceBadge}</span>
          </span>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              letterSpacing: 0.6,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            {sourceMeta}
          </span>
        </div>

        {/* Quote Body with Animated Highlighter Sweep */}
        <div style={{ position: 'relative' }}>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 76 : 88,
              fontWeight: 900,
              lineHeight: 0.65,
              color: '#CBD5E1',
              marginBottom: 12,
              userSelect: 'none',
            }}
          >
            “
          </div>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 40 : 48,
              fontWeight: 800,
              lineHeight: 1.32,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {beforeText}
            {matchText && (
              <span
                style={{
                  backgroundImage: `linear-gradient(120deg, ${accent} 0%, ${accent} 100%)`,
                  backgroundRepeat: 'no-repeat',
                  backgroundSize: `${sweepPct}% 88%`,
                  backgroundPosition: '0 85%',
                  padding: '2px 8px',
                  borderRadius: 8,
                  boxDecorationBreak: 'clone',
                  WebkitBoxDecorationBreak: 'clone',
                }}
              >
                {matchText}
              </span>
            )}
            {afterText}
          </div>
        </div>

        {/* Bottom Proof Stat + Attribution Footer */}
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 16,
            flexWrap: 'wrap',
            paddingTop: 22,
            borderTop: `2px solid ${EDITORIAL_COLORS.gridLine}`,
          }}
        >
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: isVertical ? 23 : 26,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            — {attribution}
          </div>

          {statChip && (
            <div
              style={{
                opacity: statOp,
                transform: `scale(${0.9 + statPop * 0.1})`,
                padding: '10px 22px',
                borderRadius: 999,
                backgroundColor: '#0F172A',
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 19,
                fontWeight: 800,
                color: '#FDE047',
                letterSpacing: 0.5,
              }}
            >
              {statChip}
            </div>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
