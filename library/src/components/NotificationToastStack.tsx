import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ProofToastItem {
  title: string;
  subtitle: string;
  metric: string;
  timeAgo?: string;
}

export interface NotificationToastStackProps {
  kicker?: string;
  headline?: string;
  toasts?: ProofToastItem[];
  summaryText?: string;
  accent?: string;
}

const DEFAULT_TOASTS: ProofToastItem[] = [
  {
    title: '14 receipts sorted',
    subtitle: 'Auto-tagged into clean tax categories',
    metric: '12 SEC',
    timeAgo: 'now',
  },
  {
    title: 'Weekly menu saved',
    subtitle: 'Grocery list grouped by store aisle',
    metric: '$84 SAVED',
    timeAgo: 'now',
  },
  {
    title: '3 bills audited',
    subtitle: 'Flagged 1 recurring trial before renewal',
    metric: '0 ERRORS',
    timeAgo: 'now',
  },
];

/**
 * High-dopamine sequential animated mobile-notification / time-saved proof toast stack
 * with crisp editorial pill cards, emerald checkmark badges, and spring slide-in
 * strictly inside 9:16 and 16:9 safe zones.
 */
export const NotificationToastStack: React.FC<NotificationToastStackProps> = ({
  kicker = 'LIVE PROOF FEED',
  headline = '3 Everyday Wins in 60 Seconds',
  toasts = DEFAULT_TOASTS,
  summaryText = 'TOTAL IMPACT · 42 MIN + $84 SAVED · 0 PAID APPS',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const startBase = 10;
  const stagger = 16;
  const summaryFrame = startBase + toasts.length * stagger + 4;
  const summaryPop = frame >= summaryFrame ? snappyPop(frame - summaryFrame, fps, 0) : 0;
  const summaryOp = frame >= summaryFrame ? fastOpacity(frame - summaryFrame, 0, 5) : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        padding: isVertical ? '195px 132px 460px 56px' : '90px 140px 130px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 892 : 1480,
          margin: '0 auto',
          display: 'flex',
          flexDirection: 'column',
          gap: 24,
        }}
      >
        {/* Header Strip */}
        <div
          style={{
            opacity: op,
            transform: `translateY(${(1 - pop) * 12}px)`,
            display: 'flex',
            flexDirection: 'column',
            gap: 10,
          }}
        >
          <span
            style={{
              alignSelf: 'flex-start',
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
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 44 : 52,
              fontWeight: 900,
              lineHeight: 1.12,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {headline}
          </div>
        </div>

        {/* Sequential Toast Stack */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {toasts.map((toast, idx) => {
            const tf = startBase + idx * stagger;
            const local = Math.max(0, frame - tf);
            const tPop = frame >= tf ? snappyPop(local, fps, 0) : 0;
            const tOp = frame >= tf ? fastOpacity(local, 0, 4) : 0;

            return (
              <div
                key={idx}
                style={{
                  opacity: tOp,
                  transform: `translateY(${(1 - tPop) * -22}px) scale(${0.95 + tPop * 0.05})`,
                  borderRadius: 24,
                  backgroundColor: 'rgba(255, 255, 255, 0.96)',
                  border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  boxShadow: '10px 10px 0px rgba(24, 22, 17, 0.90)',
                  padding: isVertical ? '24px 26px' : '28px 36px',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  gap: 18,
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 18, minWidth: 0 }}>
                  {/* Circular Emerald Checkmark Icon */}
                  <div
                    style={{
                      width: 56,
                      height: 56,
                      borderRadius: '50%',
                      backgroundColor: accent,
                      border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 28,
                      fontWeight: 900,
                      color: '#064E3B',
                      flexShrink: 0,
                    }}
                  >
                    ✓
                  </div>

                  {/* Notification Copy */}
                  <div style={{ display: 'flex', flexDirection: 'column', gap: 4, minWidth: 0 }}>
                    <div
                      style={{
                        fontFamily: EDITORIAL_FONTS.display,
                        fontSize: isVertical ? 30 : 34,
                        fontWeight: 800,
                        lineHeight: 1.15,
                        color: EDITORIAL_COLORS.ink,
                      }}
                    >
                      {toast.title}
                    </div>
                    <div
                      style={{
                        fontFamily: EDITORIAL_FONTS.caption,
                        fontSize: isVertical ? 22 : 24,
                        fontWeight: 600,
                        color: EDITORIAL_COLORS.inkMuted,
                      }}
                    >
                      {toast.subtitle}
                    </div>
                  </div>
                </div>

                {/* Right Metric Chip + Timestamp */}
                <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 6, flexShrink: 0 }}>
                  <span
                    style={{
                      padding: '8px 16px',
                      borderRadius: 999,
                      backgroundColor: '#0F172A',
                      border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 17,
                      fontWeight: 800,
                      color: accent,
                      whiteSpace: 'nowrap',
                    }}
                  >
                    {toast.metric}
                  </span>
                  {toast.timeAgo && (
                    <span
                      style={{
                        fontFamily: EDITORIAL_FONTS.mono,
                        fontSize: 14,
                        fontWeight: 700,
                        color: '#94A3B8',
                      }}
                    >
                      {toast.timeAgo}
                    </span>
                  )}
                </div>
              </div>
            );
          })}
        </div>

        {/* Cumulative Summary Strip */}
        {summaryText && (
          <div
            style={{
              opacity: summaryOp,
              transform: `scale(${0.94 + summaryPop * 0.06})`,
              padding: '16px 24px',
              borderRadius: 18,
              backgroundColor: '#ECFDF5',
              border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '6px 6px 0px rgba(6, 78, 59, 0.22)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 19 : 22,
              fontWeight: 800,
              color: '#064E3B',
              textAlign: 'center',
              letterSpacing: 0.5,
            }}
          >
            {summaryText}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
