import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ResourceDropCardProps {
  badge?: string;
  title?: string;
  subtitle?: string;
  keyword?: string;
  locationLabel?: string;
  items?: string[];
  accent?: string;
  exitDurationFrames?: number;
}

const DEFAULT_ITEMS = [
  '1-page browser prompt checklist (PDF + copy text)',
  '3 tested plain-English workflow templates',
  'Zero-install free-tier setup links',
];

/**
 * Retention-safe editorial visual card for pinned-comment checklists, free prompt packs,
 * or companion guide drops — crisp spring pop-in/out, safe-zone aware for both 9:16 Shorts
 * (clears right-rail x <= 948px & bottom caption zone) and 16:9 Long-Form (clears scrubber).
 */
export const ResourceDropCard: React.FC<ResourceDropCardProps> = ({
  badge = 'FREE RESOURCE DROP',
  title = 'Get the 1-Page Browser Workflow Checklist',
  subtitle = 'Ready to copy in 10 seconds · Zero email gate required',
  keyword = 'CHECKLIST',
  locationLabel = 'PINNED COMMENT BELOW',
  items = DEFAULT_ITEMS,
  accent = EDITORIAL_COLORS.accentMint,
  exitDurationFrames = 10,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;

  // Crisp spring pop-in (f0..f14) + smooth retention-safe exit (last exitDurationFrames)
  const enterPop = snappyPop(frame, fps, 0);
  const enterOp = fastOpacity(frame, 0, 4);
  const exitStart = Math.max(20, durationInFrames - Math.max(6, exitDurationFrames));
  const exitT = interpolate(frame, [exitStart, durationInFrames - 1], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.in(Easing.cubic),
  });
  const cardScale = (0.94 + enterPop * 0.06) * (1 - exitT * 0.05);
  const cardOp = enterOp * (1 - exitT);

  // Animated emerald accent sweep along top header (f6..f30)
  const sweepPct = interpolate(frame, [6, 30], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  // Gentle downward chevron bounce guiding eyes to pinned comment / description
  const t = frame / Math.max(1, fps);
  const arrowBounce = Math.sin(t * 7.0) * 4;

  const list = (items && items.length > 0 ? items : DEFAULT_ITEMS).slice(0, 3);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '200px 132px 460px 56px' : '90px 140px 140px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 884 : 1300,
          borderRadius: 30,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          overflow: 'hidden',
          transform: `scale(${cardScale}) translateY(${exitT * 10}px)`,
          opacity: cardOp,
          display: 'flex',
          flexDirection: 'column',
        }}
      >
        {/* Top Dark-Slate Drop Banner + Animated Accent Sweep */}
        <div
          style={{
            position: 'relative',
            backgroundColor: '#0F172A',
            padding: isVertical ? '18px 26px 22px 26px' : '20px 34px 24px 34px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 12,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            {/* Crisp Vector Folder/Download Icon */}
            <div
              style={{
                width: 30,
                height: 30,
                borderRadius: 10,
                backgroundColor: accent,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                flexShrink: 0,
              }}
            >
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
                <path d="M12 4v11m0 0l-4-4m4 4l4-4M5 19h14" stroke="#064E3B" strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </div>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 16 : 18,
                fontWeight: 800,
                letterSpacing: '0.05em',
                color: '#F8FAFC',
                whiteSpace: 'nowrap',
              }}
            >
              {badge}
            </span>
          </div>

          <span
            style={{
              padding: '5px 12px',
              borderRadius: 999,
              backgroundColor: '#1E293B',
              border: '1.5px solid rgba(248, 250, 252, 0.24)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 13,
              fontWeight: 800,
              color: accent,
              whiteSpace: 'nowrap',
            }}
          >
            $0 · FREE COPY
          </span>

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
                width: `${Math.round(sweepPct)}%`,
                height: '100%',
                backgroundColor: accent,
              }}
            />
          </div>
        </div>

        {/* Card Body */}
        <div
          style={{
            padding: isVertical ? '26px 26px 28px 26px' : '32px 36px 34px 36px',
            display: 'flex',
            flexDirection: 'column',
            gap: isVertical ? 18 : 22,
          }}
        >
          {/* Headline + Subtitle */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: isVertical ? 36 : 44,
                fontWeight: 900,
                lineHeight: 1.12,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {title}
            </div>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 15 : 17,
                fontWeight: 700,
                color: '#475569',
              }}
            >
              {subtitle}
            </div>
          </div>

          {/* Staggered Included Items List */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 11 }}>
            {list.map((line, idx) => {
              const delay = 8 + idx * 8;
              const itemPop = frame >= delay ? snappyPop(frame - delay, fps, 0) : 0;
              const itemOp = frame >= delay ? fastOpacity(frame - delay, 0, 5) : 0;
              return (
                <div
                  key={idx}
                  style={{
                    opacity: itemOp,
                    transform: `translateX(${(1 - itemPop) * -14}px)`,
                    padding: isVertical ? '12px 16px' : '14px 20px',
                    borderRadius: 14,
                    backgroundColor: '#ECFDF5',
                    border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                    display: 'flex',
                    alignItems: 'center',
                    gap: 12,
                  }}
                >
                  <span
                    style={{
                      width: 24,
                      height: 24,
                      borderRadius: '50%',
                      backgroundColor: accent,
                      border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 13,
                      fontWeight: 900,
                      color: '#064E3B',
                      flexShrink: 0,
                    }}
                  >
                    ✓
                  </span>
                  <span
                    style={{
                      fontFamily: EDITORIAL_FONTS.display,
                      fontSize: isVertical ? 20 : 23,
                      fontWeight: 700,
                      color: EDITORIAL_COLORS.ink,
                    }}
                  >
                    {line}
                  </span>
                </div>
              );
            })}
          </div>

          {/* Retention-Safe Action Strip: Location Pill + Keyword Badge */}
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              gap: 12,
              padding: isVertical ? '14px 18px' : '16px 22px',
              borderRadius: 18,
              backgroundColor: '#FEF9C3',
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '5px 5px 0px rgba(24, 22, 17, 0.85)',
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <span
                style={{
                  display: 'inline-flex',
                  transform: `translateY(${arrowBounce}px)`,
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 20,
                  fontWeight: 900,
                  color: EDITORIAL_COLORS.ink,
                }}
              >
                ↓
              </span>
              <span
                style={{
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: isVertical ? 15 : 18,
                  fontWeight: 900,
                  color: EDITORIAL_COLORS.ink,
                  whiteSpace: 'nowrap',
                }}
              >
                {locationLabel}
              </span>
            </div>

            {keyword && (
              <span
                style={{
                  padding: '7px 14px',
                  borderRadius: 12,
                  backgroundColor: '#0F172A',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: isVertical ? 14 : 16,
                  fontWeight: 800,
                  color: accent,
                  whiteSpace: 'nowrap',
                }}
              >
                COMMENT "{keyword}"
              </span>
            )}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
