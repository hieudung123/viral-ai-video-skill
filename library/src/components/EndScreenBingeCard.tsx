import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface EndScreenBingeCardProps {
  kicker?: string;
  headline?: string;
  subtext?: string;
  nextVideoTitle?: string;
  nextVideoMeta?: string;
  subscribeLabel?: string;
  accent?: string;
}

/**
 * 16:9 YouTube Long-Form End-Screen Bridge Frame (1920x1080):
 * - Reserves exact YouTube Studio End-Screen safe boxes (16:9 Next Video card + circular Subscribe slot).
 * - Spring-animated curved SVG pointer arrow guiding the viewer straight into the Next Video element.
 * - Strictly clears YouTube's bottom player scrubber bar (y >= 960px).
 */
export const EndScreenBingeCard: React.FC<EndScreenBingeCardProps> = ({
  kicker = 'WATCH THIS NEXT · PART 2',
  headline = 'Now automate your weekly Sunday brief in 6 minutes',
  subtext = 'Your inbox is live — click the next video to wire the 1-click weekly summary automatically.',
  nextVideoTitle = 'Auto-Generate Your 5-Min Sunday Brief',
  nextVideoMeta = '6:14 · ZERO CODE · FREE TEMPLATE',
  subscribeLabel = 'CHANNEL',
  accent = '#2563EB',
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const arrowDelay = 10;
  const arrowLocal = Math.max(0, frame - arrowDelay);
  const arrowPop = frame >= arrowDelay ? snappyPop(arrowLocal, fps, 0) : 0;
  const arrowOp = frame >= arrowDelay ? fastOpacity(arrowLocal, 0, 5) : 0;
  const pulse = 0.68 + 0.32 * Math.sin(frame * 0.22);

  // Curved SVG arrow from left bridge card (x=1015, y=410) to Next Video slot left edge (x=1150, y=355)
  const startX = 1010;
  const startY = 420;
  const ctrlX = 1075;
  const ctrlY = 345;
  const endX = 1148;
  const endY = 358;
  const pathD = `M ${startX} ${startY} Q ${ctrlX} ${ctrlY} ${endX} ${endY}`;
  const pathLen = 190;
  const dashOffset = pathLen * (1 - Math.min(1, arrowPop));

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        padding: '96px 96px 140px 96px',
      }}
    >
      {/* Left Bridge Story Column (x: 96..1016, y: 96..900) */}
      <div
        style={{
          position: 'absolute',
          left: 96,
          top: 120,
          width: 900,
          borderRadius: 32,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `4px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: '54px 56px',
          transform: `scale(${0.95 + pop * 0.05})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: 28,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16 }}>
          <span
            style={{
              padding: '10px 24px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightYellow,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 21,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {kicker}
          </span>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 19,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            NEXT STEP →
          </span>
        </div>

        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 56,
            fontWeight: 800,
            lineHeight: 1.14,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {headline}
        </div>

        <div
          style={{
            fontFamily: EDITORIAL_FONTS.caption,
            fontSize: 28,
            fontWeight: 600,
            lineHeight: 1.4,
            color: EDITORIAL_COLORS.inkMuted,
          }}
        >
          {subtext}
        </div>

        {/* 2 compact continuity proof pills */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 20, marginTop: 6 }}>
          <div
            style={{
              padding: '20px 24px',
              borderRadius: 18,
              backgroundColor: '#ECFDF5',
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            }}
          >
            <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 17, fontWeight: 800, color: '#065F46' }}>
              STEP 01 · CONTINUES DIRECTLY
            </div>
            <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 24, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 6 }}>
              Uses the exact folder you just made
            </div>
          </div>
          <div
            style={{
              padding: '20px 24px',
              borderRadius: 18,
              backgroundColor: '#EFF6FF',
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            }}
          >
            <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 17, fontWeight: 800, color: '#1E40AF' }}>
              STEP 02 · 6-MIN SETUP
            </div>
            <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 24, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 6 }}>
              Zero extra paid tools required
            </div>
          </div>
        </div>
      </div>

      {/* Right Column: Exact YouTube Studio End-Screen Element Safe Boxes */}
      {/* 1. Next Video 16:9 Element Slot (620x349 at x=1168, y=175) */}
      <div
        style={{
          position: 'absolute',
          left: 1168,
          top: 175,
          width: 620,
          height: 349,
          borderRadius: 24,
          backgroundColor: 'rgba(15, 23, 42, 0.94)',
          border: `4px dashed ${EDITORIAL_COLORS.accentMint}`,
          boxShadow: '0 16px 36px rgba(15, 23, 42, 0.25)',
          padding: '32px 36px',
          display: 'flex',
          flexDirection: 'column',
          justifyContent: 'space-between',
          opacity: op,
          transform: `scale(${0.95 + pop * 0.05})`,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <span
            style={{
              padding: '7px 16px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.accentMint,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            NEXT VIDEO · 16:9 SLOT
          </span>
          <span
            style={{
              width: 14,
              height: 14,
              borderRadius: '50%',
              backgroundColor: EDITORIAL_COLORS.accentMint,
              opacity: pulse,
            }}
          />
        </div>

        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 38,
            fontWeight: 800,
            lineHeight: 1.18,
            color: '#F8FAFC',
          }}
        >
          {nextVideoTitle}
        </div>

        <div
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 18,
            fontWeight: 700,
            color: '#94A3B8',
            letterSpacing: 0.6,
          }}
        >
          {nextVideoMeta}
        </div>
      </div>

      {/* 2. Subscribe Circle Element Slot (184x184 at x=1386, y=612 — clears y>=960 scrubber!) */}
      <div
        style={{
          position: 'absolute',
          left: 1386,
          top: 612,
          width: 184,
          height: 184,
          borderRadius: '50%',
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `4px dashed ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '8px 8px 0px rgba(24, 22, 17, 0.22)',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          gap: 6,
          opacity: op,
          transform: `scale(${0.92 + pop * 0.08})`,
        }}
      >
        <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 15, fontWeight: 800, color: EDITORIAL_COLORS.inkMuted }}>
          END-SCREEN
        </span>
        <span style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 22, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
          {subscribeLabel}
        </span>
        <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 14, fontWeight: 700, color: accent }}>
          CIRCLE SLOT
        </span>
      </div>

      {/* Spring-Animated Curved SVG Pointer Arrow */}
      <svg
        width={width}
        height={height}
        viewBox={`0 0 ${width} ${height}`}
        style={{ position: 'absolute', inset: 0, pointerEvents: 'none', zIndex: 40 }}
      >
        <path
          d={pathD}
          fill="none"
          stroke="#FFFFFF"
          strokeWidth={14}
          strokeLinecap="round"
          strokeDasharray={pathLen}
          strokeDashoffset={dashOffset}
          opacity={arrowOp * 0.92}
        />
        <path
          d={pathD}
          fill="none"
          stroke={accent}
          strokeWidth={8}
          strokeLinecap="round"
          strokeDasharray={pathLen}
          strokeDashoffset={dashOffset}
          opacity={arrowOp}
        />
        <polyline
          points={`${endX - 24},${endY - 16} ${endX},${endY} ${endX - 22},${endY + 18}`}
          fill="none"
          stroke="#FFFFFF"
          strokeWidth={13}
          strokeLinecap="round"
          strokeLinejoin="round"
          opacity={arrowPop > 0.65 ? arrowOp : 0}
        />
        <polyline
          points={`${endX - 24},${endY - 16} ${endX},${endY} ${endX - 22},${endY + 18}`}
          fill="none"
          stroke={accent}
          strokeWidth={7.5}
          strokeLinecap="round"
          strokeLinejoin="round"
          opacity={arrowPop > 0.65 ? arrowOp : 0}
        />
      </svg>
    </AbsoluteFill>
  );
};
