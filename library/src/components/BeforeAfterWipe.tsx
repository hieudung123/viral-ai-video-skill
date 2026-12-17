import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface BeforeAfterWipeProps {
  title?: string;
  beforeLabel?: string;
  afterLabel?: string;
  beforeTitle?: string;
  afterTitle?: string;
  beforeItems?: string[];
  afterItems?: string[];
  orientation?: 'horizontal' | 'vertical';
  accent?: string;
}

/**
 * Smooth animated split-screen wipe revealing "Before: Manual Way" -> "After: 1-Click AI Result"
 * with a crisp neo-brutalist divider handle and strict 9:16 / 16:9 safe-zone padding.
 */
export const BeforeAfterWipe: React.FC<BeforeAfterWipeProps> = ({
  title = 'Manual Work vs 1-Click AI Workflow',
  beforeLabel = 'BEFORE · MANUAL',
  afterLabel = 'AFTER · 1-CLICK AI',
  beforeTitle = '45 min copy-paste',
  afterTitle = '18 sec clean brief',
  beforeItems = [
    'Open 4 scattered docs & raw notes',
    'Manually retype action items & owners',
    'Format slides by hand before meeting',
  ],
  afterItems = [
    'Drop 1 voice memo into browser tab',
    'Auto-extract decisions, dates & owners',
    'Export 1-page formatted brief in 1 click',
  ],
  orientation = 'horizontal',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  // Smooth wipe sweep: starts showing mostly Before (18%), sweeps across to reveal After (84%)
  const sweepStart = 10;
  const sweepEnd = Math.max(24, Math.min(durationInFrames - 18, Math.round(fps * 2.1)));
  const revealPct = interpolate(frame, [sweepStart, sweepEnd], [18, 84], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });

  const isHoriz = orientation === 'horizontal';
  const afterClip = isHoriz
    ? `inset(0 ${100 - revealPct}% 0 0)`
    : `inset(0 0 ${100 - revealPct}% 0)`;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        padding: isVertical ? '185px 132px 460px 56px' : '84px 120px 140px 120px',
      }}
    >
      {/* Header strip */}
      <div
        style={{
          marginBottom: 22,
          opacity: op,
          transform: `translateY(${(1 - pop) * 14}px)`,
        }}
      >
        <div
          style={{
            display: 'inline-block',
            padding: '7px 18px',
            borderRadius: 999,
            backgroundColor: EDITORIAL_COLORS.highlightYellow,
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: isVertical ? 19 : 20,
            fontWeight: 800,
            color: EDITORIAL_COLORS.ink,
            marginBottom: 10,
          }}
        >
          BEFORE / AFTER WIPE
        </div>
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 42 : 48,
            fontWeight: 800,
            lineHeight: 1.15,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {title}
        </div>
      </div>

      {/* Wipe comparison viewport */}
      <div
        style={{
          position: 'relative',
          width: '100%',
          height: isVertical ? 760 : 620,
          borderRadius: 28,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.92)',
          overflow: 'hidden',
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          transform: `scale(${0.95 + pop * 0.05})`,
          opacity: op,
        }}
      >
        {/* BEFORE LAYER (full canvas underneath) */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            backgroundColor: '#FFF1F2',
            padding: isVertical ? '36px 34px' : '44px 56px',
            display: 'flex',
            flexDirection: 'column',
            justifyContent: 'space-between',
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <span
              style={{
                padding: '8px 16px',
                borderRadius: 999,
                backgroundColor: '#FECDD3',
                border: '2px solid #9F1239',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 800,
                color: '#881337',
              }}
            >
              {beforeLabel}
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                fontWeight: 800,
                color: '#9F1239',
              }}
            >
              SLOW
            </span>
          </div>

          <div>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: isVertical ? 44 : 52,
                fontWeight: 800,
                color: '#881337',
                marginBottom: 22,
                textDecoration: 'line-through',
                textDecorationThickness: 3,
              }}
            >
              {beforeTitle}
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {beforeItems.map((item, idx) => (
                <div
                  key={idx}
                  style={{
                    padding: '18px 22px',
                    borderRadius: 16,
                    backgroundColor: 'rgba(255, 255, 255, 0.85)',
                    border: '2px solid #FDA4AF',
                    fontFamily: EDITORIAL_FONTS.display,
                    fontSize: isVertical ? 25 : 28,
                    fontWeight: 700,
                    color: '#9F1239',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 14,
                  }}
                >
                  <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontWeight: 800 }}>✕</span>
                  <span>{item}</span>
                </div>
              ))}
            </div>
          </div>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              color: '#9F1239',
              opacity: 0.85,
            }}
          >
            HIGH FRICTION · REPETITIVE STEPS
          </div>
        </div>

        {/* AFTER LAYER (clipped by animated wipe) */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            clipPath: afterClip,
            backgroundColor: '#ECFDF5',
            padding: isVertical ? '36px 34px' : '44px 56px',
            display: 'flex',
            flexDirection: 'column',
            justifyContent: 'space-between',
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <span
              style={{
                padding: '8px 16px',
                borderRadius: 999,
                backgroundColor: accent,
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {afterLabel}
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                fontWeight: 800,
                color: '#065F46',
              }}
            >
              1-CLICK
            </span>
          </div>

          <div>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: isVertical ? 44 : 52,
                fontWeight: 800,
                color: '#064E3B',
                marginBottom: 22,
              }}
            >
              {afterTitle}
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {afterItems.map((item, idx) => (
                <div
                  key={idx}
                  style={{
                    padding: '18px 22px',
                    borderRadius: 16,
                    backgroundColor: EDITORIAL_COLORS.bgWhite,
                    border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                    boxShadow: '4px 4px 0px rgba(6, 78, 59, 0.16)',
                    fontFamily: EDITORIAL_FONTS.display,
                    fontSize: isVertical ? 25 : 28,
                    fontWeight: 700,
                    color: EDITORIAL_COLORS.ink,
                    display: 'flex',
                    alignItems: 'center',
                    gap: 14,
                  }}
                >
                  <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontWeight: 800, color: '#059669' }}>✓</span>
                  <span>{item}</span>
                </div>
              ))}
            </div>
          </div>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: '#065F46',
            }}
          >
            FREE BROWSER WORKFLOW · SAVES 44 MIN
          </div>
        </div>

        {/* Animated Divider Line + Handle */}
        <div
          style={{
            position: 'absolute',
            ...(isHoriz
              ? {
                  left: `${revealPct}%`,
                  top: 0,
                  bottom: 0,
                  width: 5,
                  transform: 'translateX(-50%)',
                }
              : {
                  top: `${revealPct}%`,
                  left: 0,
                  right: 0,
                  height: 5,
                  transform: 'translateY(-50%)',
                }),
            backgroundColor: EDITORIAL_COLORS.borderInk,
            zIndex: 10,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          <div
            style={{
              width: 54,
              height: 54,
              borderRadius: '50%',
              backgroundColor: EDITORIAL_COLORS.bgWhite,
              border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '0 6px 16px rgba(15, 23, 42, 0.28)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 22,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
              flexShrink: 0,
            }}
          >
            {isHoriz ? '⇄' : '⇅'}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
