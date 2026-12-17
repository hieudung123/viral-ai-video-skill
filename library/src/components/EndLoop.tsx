import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface EndLoopProps {
  ctaMode?: string;
  headline?: string;
  subtext?: string;
  items?: string[];
  seamlessLoopTransition?: boolean;
}

/**
 * Non-generic End Card / Seamless Loop Anchor (Gate V02 compliant: zero generic follow-envelope).
 * Automatically adapts between rich 9:16 vertical checklist card and wide 16:9 outro layout.
 */
export const EndLoop: React.FC<EndLoopProps> = ({
  ctaMode = 'pinned-comment',
  headline,
  subtext,
  items,
  seamlessLoopTransition = false,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const pop = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const isHorizontal = width > height;
  const mode = ctaMode.toLowerCase();

  // Optional final-8-frame seamless loop-back glide (100% no-op when false)
  const exitFrames = 8;
  const exitStart = Math.max(8, durationInFrames - exitFrames);
  const loopExit = seamlessLoopTransition
    ? interpolate(frame, [exitStart, Math.max(exitStart + 1, durationInFrames - 1)], [0, 1], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 0;
  const cardOpacity = op * (1 - loopExit * 0.92);
  const cardExitY = loopExit * -28;

  if (isHorizontal) {
    return (
      <AbsoluteFill
        style={{
          backgroundColor: EDITORIAL_COLORS.bgPaper,
          backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
          backgroundSize: '60px 60px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '72px 110px',
        }}
      >
        <div
          style={{
            width: '100%',
            maxWidth: 1580,
            borderRadius: 34,
            backgroundColor: EDITORIAL_COLORS.bgWhite,
            border: `4px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '16px 16px 0px rgba(24, 22, 17, 0.92)',
            padding: '64px 72px',
            transform: `translateY(${cardExitY}px) scale(${0.94 + pop * 0.06})`,
            opacity: cardOpacity,
            display: 'flex',
            flexDirection: 'column',
            gap: 36,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <span
              style={{
                display: 'inline-block',
                padding: '10px 26px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.highlightMint,
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 22,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              FREE TEMPLATE IN DESCRIPTION
            </span>
            <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 20, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted }}>
              READY IN 5 MINUTES
            </span>
          </div>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 60,
              fontWeight: 800,
              lineHeight: 1.15,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {headline || 'Grab the free copyable template in the description'}
          </div>

          {/* 3-step workspace recap strip */}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 24 }}>
            {[
              { num: '01', title: 'Single Inbox', desc: 'Collect PDFs & links in one folder', bg: '#FEF9C3' },
              { num: '02', title: 'Auto-Summary', desc: '3 takeaways + 1 action automatically', bg: '#DBEAFE' },
              { num: '03', title: 'Sunday Digest', desc: '5-minute searchable weekly brief', bg: '#DCFCE7' },
            ].map((step) => (
              <div
                key={step.num}
                style={{
                  padding: '26px 28px',
                  borderRadius: 20,
                  backgroundColor: step.bg,
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                }}
              >
                <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 18, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted }}>
                  STEP {step.num}
                </div>
                <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 28, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 6 }}>
                  {step.title}
                </div>
                <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 21, color: EDITORIAL_COLORS.inkMuted, marginTop: 6 }}>
                  {step.desc}
                </div>
              </div>
            ))}
          </div>

          {subtext && (
            <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 28, color: EDITORIAL_COLORS.inkMuted }}>
              {subtext}
            </div>
          )}
        </div>
      </AbsoluteFill>
    );
  }

  // Vertical 9:16 rich checklist outro card inside safe zone (top >= 185px, bottom <= 1340px, right >= 132px)
  const badgeText =
    mode === 'comment-keyword'
      ? 'UTILITY RESOURCE'
      : mode === 'pinned-comment'
        ? 'PINNED COMMENT ↓'
        : 'TRY IT TODAY';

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
          padding: '48px 44px',
          transform: `translateY(${cardExitY}px) scale(${0.92 + pop * 0.08})`,
          opacity: cardOpacity,
          display: 'flex',
          flexDirection: 'column',
          gap: 24,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12 }}>
          <div
            style={{
              padding: '10px 24px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightMint,
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 22,
              fontWeight: 700,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {badgeText}
          </div>
          {seamlessLoopTransition && (
            <div
              style={{
                padding: '8px 16px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              SEAMLESS LOOP ↺
            </div>
          )}
        </div>
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 50,
            fontWeight: 800,
            lineHeight: 1.18,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {headline || 'All free links are in the pinned comment'}
        </div>

        {/* 3-item mini checklist preview */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {(items && items.length > 0
            ? items
            : [
                '1. Drop any voice memo into the browser tab',
                '2. Auto-extract decisions & owners in 18s',
                '3. Export your 1-page summary brief free',
              ]
          ).map((item) => (
            <div
              key={item}
              style={{
                padding: '14px 20px',
                borderRadius: 14,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 24,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {item}
            </div>
          ))}
        </div>

        {subtext && (
          <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 25, color: EDITORIAL_COLORS.inkMuted }}>
            {subtext}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
