import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface KeyboardShortcutBadgeProps {
  kicker?: string;
  headline?: string;
  keys?: string[];
  actionLabel?: string;
  altNote?: string;
  accent?: string;
}

/**
 * Tactile 3D mechanical keycap overlay (e.g., Ctrl + Shift + V) with sequential
 * physical key press-down spring, crisp 3D bezel/shadow depth, and plain-English
 * action pill strictly inside 9:16 and 16:9 safe zones.
 */
export const KeyboardShortcutBadge: React.FC<KeyboardShortcutBadgeProps> = ({
  kicker = 'POWER SHORTCUT',
  headline = 'Paste Clean Text Anywhere',
  keys = ['Ctrl', 'Shift', 'V'],
  actionLabel = 'Paste Clean Prompt — Zero Formatting',
  altNote = 'Mac equivalent: ⌘ + ⇧ + V · Works in every browser & doc app',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  // Sequential key press start frames -> held together -> release at f82
  const pressBase = 16;
  const pressStep = 12;
  const releaseStart = pressBase + keys.length * pressStep + 22;
  const actionFrame = pressBase + (keys.length - 1) * pressStep + 6;
  const actionPop = frame >= actionFrame ? snappyPop(frame - actionFrame, fps, 0) : 0;
  const actionOp = frame >= actionFrame ? fastOpacity(frame - actionFrame, 0, 5) : 0;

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
          maxWidth: isVertical ? 892 : 1460,
          borderRadius: 32,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '44px 38px' : '54px 66px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: isVertical ? 28 : 32,
        }}
      >
        {/* Top Kicker + Tag */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, flexWrap: 'wrap' }}>
          <span
            style={{
              padding: '8px 20px',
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
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            1-SECOND HABIT
          </span>
        </div>

        {/* Headline */}
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 42 : 50,
            fontWeight: 900,
            lineHeight: 1.14,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {headline}
        </div>

        {/* Tactile 3D Keycap Tray */}
        <div
          style={{
            borderRadius: 24,
            backgroundColor: '#0F172A',
            border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: isVertical ? '46px 24px 52px 24px' : '54px 42px 60px 42px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            gap: isVertical ? 18 : 26,
            flexWrap: 'wrap',
          }}
        >
          {keys.map((keyLabel, idx) => {
            const pStart = pressBase + idx * pressStep;
            const pressDown = interpolate(frame, [pStart, pStart + 4], [0, 1], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            });
            const releaseUp = interpolate(frame, [releaseStart, releaseStart + 6], [0, 1], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            });
            const pressed = Math.max(0, pressDown - releaseUp);
            const dropPx = pressed * 9;
            const shadowDepth = Math.max(3, Math.round(12 - dropPx));
            const isLit = pressed > 0.35;

            return (
              <React.Fragment key={`${keyLabel}-${idx}`}>
                {idx > 0 && (
                  <span
                    style={{
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: isVertical ? 36 : 42,
                      fontWeight: 900,
                      color: '#64748B',
                    }}
                  >
                    +
                  </span>
                )}
                <div
                  style={{
                    minWidth: keyLabel.length <= 2 ? (isVertical ? 112 : 132) : isVertical ? 164 : 190,
                    height: isVertical ? 112 : 126,
                    borderRadius: 20,
                    backgroundColor: isLit ? accent : '#F8FAFC',
                    border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
                    boxShadow: `0px ${shadowDepth}px 0px ${isLit ? '#047857' : '#475569'}, 0px ${shadowDepth + 6}px 18px rgba(0,0,0,0.45)`,
                    transform: `translateY(${dropPx}px)`,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    padding: '0 26px',
                    fontFamily: EDITORIAL_FONTS.mono,
                    fontSize: isVertical ? 40 : 46,
                    fontWeight: 900,
                    color: isLit ? '#064E3B' : '#0F172A',
                    letterSpacing: 0.5,
                  }}
                >
                  {keyLabel}
                </div>
              </React.Fragment>
            );
          })}
        </div>

        {/* Plain-English Action Pill */}
        <div
          style={{
            opacity: actionOp,
            transform: `scale(${0.92 + actionPop * 0.08})`,
            padding: '18px 26px',
            borderRadius: 18,
            backgroundColor: '#ECFDF5',
            border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '6px 6px 0px rgba(6, 78, 59, 0.20)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            gap: 12,
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 28 : 32,
            fontWeight: 800,
            color: '#064E3B',
            textAlign: 'center',
          }}
        >
          <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontWeight: 900 }}>✓</span>
          <span>{actionLabel}</span>
        </div>

        {/* Platform Helper Note */}
        {altNote && (
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 17 : 19,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
              textAlign: 'center',
            }}
          >
            {altNote}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
