import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ChapterTitleSlateProps {
  chapterNumber?: number;
  totalChapters?: number;
  title?: string;
  subtitle?: string;
  durationHint?: string;
  accent?: string;
}

/**
 * Clean 16:9 YouTube Long-Form chapter-transition slate (1920x1080) with animated
 * chapter number badge ("CHAPTER 02"), crisp 2-4 word title, subtitle takeaway,
 * and segmented step progress dots strictly inside safe zones.
 */
export const ChapterTitleSlate: React.FC<ChapterTitleSlateProps> = ({
  chapterNumber = 2,
  totalChapters = 4,
  title = 'Wire the Auto-Summary',
  subtitle = 'Drop any PDF or voice memo to extract 3 takeaways and 1 next action in 18 seconds.',
  durationHint = '2 MIN WALKTHROUGH',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const safeTotal = Math.max(1, Math.min(8, Math.round(totalChapters)));
  const safeCurrent = Math.max(1, Math.min(safeTotal, Math.round(chapterNumber)));
  const paddedNum = String(safeCurrent).padStart(2, '0');

  const barSweep = interpolate(frame, [8, 38], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  const subPop = frame >= 8 ? snappyPop(frame - 8, fps, 0) : 0;
  const subOp = frame >= 8 ? fastOpacity(frame - 8, 0, 5) : 0;
  const activePulse = 0.72 + 0.28 * Math.sin(frame * 0.24);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '96px 140px 140px 140px',
      }}
    >
      <div
        style={{
          position: 'relative',
          width: '100%',
          maxWidth: 1460,
          borderRadius: 36,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `4px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '16px 16px 0px rgba(24, 22, 17, 0.92)',
          padding: '64px 74px',
          overflow: 'hidden',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: 32,
        }}
      >
        {/* Subtle giant chapter number watermark in top-right */}
        <div
          style={{
            position: 'absolute',
            right: 54,
            top: 26,
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 210,
            fontWeight: 900,
            lineHeight: 0.9,
            color: 'rgba(15, 23, 42, 0.055)',
            userSelect: 'none',
            pointerEvents: 'none',
          }}
        >
          {paddedNum}
        </div>

        {/* Top Header Row: CHAPTER 02 Pill + Duration Hint */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16, zIndex: 2 }}>
          <div style={{ display: 'inline-flex', alignItems: 'center', gap: 14 }}>
            <span
              style={{
                padding: '10px 26px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.highlightYellow,
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 22,
                fontWeight: 800,
                letterSpacing: 1,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              CHAPTER {paddedNum}
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                fontWeight: 700,
                color: EDITORIAL_COLORS.inkMuted,
              }}
            >
              {safeCurrent} OF {safeTotal}
            </span>
          </div>

          {durationHint && (
            <span
              style={{
                padding: '8px 20px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 19,
                fontWeight: 700,
                color: EDITORIAL_COLORS.inkMuted,
              }}
            >
              {durationHint}
            </span>
          )}
        </div>

        {/* Crisp 2-4 Word Chapter Title */}
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 82,
            fontWeight: 900,
            lineHeight: 1.08,
            letterSpacing: -1.5,
            color: EDITORIAL_COLORS.ink,
            zIndex: 2,
          }}
        >
          {title}
        </div>

        {/* Animated Emerald Accent Rule */}
        <div
          style={{
            width: '100%',
            height: 8,
            borderRadius: 999,
            backgroundColor: '#E2E8F0',
            overflow: 'hidden',
            zIndex: 2,
          }}
        >
          <div
            style={{
              width: `${barSweep}%`,
              height: '100%',
              backgroundColor: accent,
              borderRadius: 999,
            }}
          />
        </div>

        {/* Subtitle Takeaway */}
        {subtitle && (
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: 32,
              fontWeight: 600,
              lineHeight: 1.38,
              color: EDITORIAL_COLORS.inkMuted,
              maxWidth: 1180,
              opacity: subOp,
              transform: `translateY(${(1 - subPop) * 10}px)`,
              zIndex: 2,
            }}
          >
            {subtitle}
          </div>
        )}

        {/* Segmented Step Progress Dots Footer */}
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            paddingTop: 22,
            borderTop: `2px solid ${EDITORIAL_COLORS.gridLine}`,
            zIndex: 2,
          }}
        >
          <div style={{ display: 'inline-flex', alignItems: 'center', gap: 12 }}>
            {Array.from({ length: safeTotal }).map((_, idx) => {
              const stepNum = idx + 1;
              const isDone = stepNum < safeCurrent;
              const isActive = stepNum === safeCurrent;
              return (
                <div
                  key={stepNum}
                  style={{
                    width: isActive ? 64 : 26,
                    height: 16,
                    borderRadius: 999,
                    backgroundColor: isDone || isActive ? accent : '#E2E8F0',
                    border: `2.5px solid ${isDone || isActive ? EDITORIAL_COLORS.borderInk : '#CBD5E1'}`,
                    opacity: isActive ? activePulse : 1,
                  }}
                />
              );
            })}
          </div>

          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 19,
              fontWeight: 800,
              color: '#065F46',
              letterSpacing: 0.6,
            }}
          >
            PROGRESS · {Math.round((safeCurrent / safeTotal) * 100)}%
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
