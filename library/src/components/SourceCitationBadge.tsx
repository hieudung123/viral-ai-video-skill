import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface SourceCitationBadgeProps {
  badge?: string;
  sourceLabel?: string;
  headline?: string;
  receiptLine?: string;
  caveat?: string;
  timestamp?: string;
  accent?: string;
  compact?: boolean;
}

/**
 * Crisp editorial verification receipt badge (e.g. VERIFIED RECEIPT · 02:14 · LIVE TEST)
 * with human-test caveat line and animated emerald accent bar strictly inside 9:16 and 16:9
 * safe zones — engineered to visually separate human-verified demos from AI slop.
 */
export const SourceCitationBadge: React.FC<SourceCitationBadgeProps> = ({
  badge = 'VERIFIED RECEIPT · 02:14 · LIVE TEST',
  sourceLabel = 'REAL SCREEN RECORDING',
  headline = 'Tested Live on 14-Page PDF',
  receiptLine = 'Output matched 100% of invoice totals in 19 seconds — zero manual edits.',
  caveat = 'Honest caveat: scanned handwritten notes still need 1 quick pass.',
  timestamp = '02:14',
  accent = EDITORIAL_COLORS.accentMint,
  compact = false,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  // Smooth cubic-eased animated emerald accent bar (f6..f36)
  const barProgress = interpolate(frame, [6, 36], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  // Staggered reveal for proof receipt (f14+) and human caveat (f28+)
  const receiptPop = frame >= 14 ? snappyPop(frame - 14, fps, 0) : 0;
  const receiptOp = frame >= 14 ? fastOpacity(frame - 14, 0, 5) : 0;
  const caveatPop = frame >= 28 ? snappyPop(frame - 28, fps, 0) : 0;
  const caveatOp = frame >= 28 ? fastOpacity(frame - 28, 0, 5) : 0;

  // Subtle verification checkmark glow pulse
  const t = frame / Math.max(1, fps);
  const pulse = 0.72 + 0.28 * Math.sin(t * 6.0);

  const badgePill = (
    <div
      style={{
        position: 'relative',
        overflow: 'hidden',
        borderRadius: 18,
        backgroundColor: '#0F172A',
        border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
        boxShadow: compact ? '6px 6px 0px rgba(24, 22, 17, 0.88)' : '6px 6px 0px rgba(15, 23, 42, 0.22)',
        padding: compact ? '14px 20px 18px 20px' : '16px 22px 20px 22px',
        display: 'flex',
        flexDirection: 'column',
        gap: 6,
      }}
    >
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 11 }}>
          {/* Crisp Vector Checkmark Circle */}
          <div
            style={{
              width: 26,
              height: 26,
              borderRadius: '50%',
              backgroundColor: accent,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              flexShrink: 0,
              boxShadow: `0 0 ${Math.round(8 * pulse)}px ${accent}`,
            }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
              <path d="M5 13l4 4L19 7" stroke="#064E3B" strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </div>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: compact ? 15 : isVertical ? 17 : 20,
              fontWeight: 800,
              letterSpacing: '0.03em',
              color: '#F8FAFC',
              whiteSpace: 'nowrap',
            }}
          >
            {badge}
          </span>
        </div>

        <span
          style={{
            padding: '4px 10px',
            borderRadius: 999,
            backgroundColor: '#1E293B',
            border: '1.5px solid rgba(248, 250, 252, 0.22)',
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 12,
            fontWeight: 800,
            color: accent,
            whiteSpace: 'nowrap',
          }}
        >
          REC {timestamp}
        </span>
      </div>

      {/* Animated Emerald Accent Bar along bottom of pill */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          bottom: 0,
          height: 5,
          backgroundColor: '#1E293B',
        }}
      >
        <div
          style={{
            width: `${Math.round(barProgress * 100)}%`,
            height: '100%',
            backgroundColor: accent,
            boxShadow: `0 0 10px ${accent}`,
          }}
        />
      </div>
    </div>
  );

  if (compact) {
    return (
      <div style={{ transform: `scale(${0.92 + pop * 0.08})`, opacity: op }}>
        {badgePill}
      </div>
    );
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
        padding: isVertical ? '210px 132px 470px 56px' : '100px 140px 150px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 884 : 1260,
          borderRadius: 30,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '32px 30px' : '40px 46px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: 20,
        }}
      >
        {/* Top Verification Receipt Pill with Animated Emerald Bar */}
        {badgePill}

        {/* Editorial Source Kicker + Headline */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 10 }}>
            <span
              style={{
                padding: '5px 12px',
                borderRadius: 999,
                backgroundColor: '#FEF9C3',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {sourceLabel}
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: '#065F46',
              }}
            >
              ANTI-SLOP VERIFIED
            </span>
          </div>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 38 : 46,
              fontWeight: 900,
              lineHeight: 1.12,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {headline}
          </div>
        </div>

        {/* Real Receipt Proof Box */}
        <div
          style={{
            opacity: receiptOp,
            transform: `translateY(${(1 - receiptPop) * 12}px)`,
            borderRadius: 18,
            backgroundColor: '#ECFDF5',
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            borderLeft: `8px solid ${accent}`,
            padding: '16px 20px',
            display: 'flex',
            flexDirection: 'column',
            gap: 6,
          }}
        >
          <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 12, fontWeight: 800, color: '#065F46' }}>
            ✓ HANDS-ON RESULT
          </span>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 22 : 25,
              fontWeight: 700,
              lineHeight: 1.32,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {receiptLine}
          </div>
        </div>

        {/* Human-Test Caveat Box (Authenticity Signal) */}
        <div
          style={{
            opacity: caveatOp,
            transform: `translateY(${(1 - caveatPop) * 12}px)`,
            borderRadius: 18,
            backgroundColor: '#FFFBEB',
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            borderLeft: '8px solid #F59E0B',
            padding: '15px 20px',
            display: 'flex',
            flexDirection: 'column',
            gap: 6,
          }}
        >
          <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 12, fontWeight: 800, color: '#92400E' }}>
            ! HUMAN-TEST CAVEAT
          </span>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 20 : 23,
              fontWeight: 700,
              lineHeight: 1.32,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {caveat}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
