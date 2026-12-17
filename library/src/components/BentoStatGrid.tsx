import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface BentoStatItem {
  label: string;
  value: string;
  note?: string;
  bg?: string;
  accent?: string;
}

export interface BentoStatGridProps {
  kicker?: string;
  headline?: string;
  subtitle?: string;
  items?: BentoStatItem[];
}

const DEFAULT_BENTO_ITEMS: BentoStatItem[] = [
  {
    label: 'TIME SAVED',
    value: '42 MIN',
    note: 'Per weekly brief',
    bg: '#ECFDF5',
    accent: '#059669',
  },
  {
    label: 'COST',
    value: '$0/MO',
    note: 'Free browser tab',
    bg: '#EFF6FF',
    accent: '#2563EB',
  },
  {
    label: 'STEPS',
    value: '3 CLICKS',
    note: 'Zero installs',
    bg: '#FFFBEB',
    accent: '#D97706',
  },
  {
    label: 'ACCURACY',
    value: '99%',
    note: 'Verified live',
    bg: '#F5F3FF',
    accent: '#7C3AED',
  },
];

const TILE_PALETTES = [
  { bg: '#ECFDF5', accent: '#059669' },
  { bg: '#EFF6FF', accent: '#2563EB' },
  { bg: '#FFFBEB', accent: '#D97706' },
  { bg: '#F5F3FF', accent: '#7C3AED' },
];

/**
 * Crisp editorial 2x2 KPI summary bento grid (e.g. TIME SAVED: 42 MIN, COST: $0/MO,
 * STEPS: 3 CLICKS, ACCURACY: 99%) with staggered spring tile pop-ins, subtle pastel
 * accent cards, and bold display numerals strictly inside 9:16 and 16:9 safe zones.
 */
export const BentoStatGrid: React.FC<BentoStatGridProps> = ({
  kicker = 'WORKFLOW RESULTS',
  headline = '4 Numbers That Matter',
  subtitle = 'Verified live in 1 browser tab · Zero paid subscriptions',
  items = DEFAULT_BENTO_ITEMS,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const tiles = (items && items.length > 0 ? items : DEFAULT_BENTO_ITEMS).slice(0, 4);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '200px 132px 460px 56px' : '88px 140px 140px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 884 : 1320,
          borderRadius: 30,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '30px 28px' : '36px 42px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: isVertical ? 20 : 24,
        }}
      >
        {/* Header Row */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12 }}>
            <span
              style={{
                padding: '5px 14px',
                borderRadius: 999,
                backgroundColor: '#FEF9C3',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {kicker}
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: '#065F46',
              }}
            >
              ✓ LIVE BENCHMARK
            </span>
          </div>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 38 : 44,
              fontWeight: 900,
              lineHeight: 1.1,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {headline}
          </div>
        </div>

        {/* 2x2 Editorial Bento Grid with Staggered Spring Pop-Ins */}
        <div
          style={{
            display: 'grid',
            gridTemplateColumns: '1fr 1fr',
            gap: isVertical ? 16 : 20,
          }}
        >
          {tiles.map((item, idx) => {
            const delay = 6 + idx * 10; // f6, f16, f26, f36
            const tilePop = frame >= delay ? snappyPop(frame - delay, fps, 0) : 0;
            const tileOp = frame >= delay ? fastOpacity(frame - delay, 0, 5) : 0;
            const palette = TILE_PALETTES[idx % TILE_PALETTES.length];
            const bg = item.bg || palette.bg;
            const accent = item.accent || palette.accent;

            return (
              <div
                key={idx}
                style={{
                  opacity: tileOp,
                  transform: `translateY(${(1 - tilePop) * 18}px) scale(${0.92 + tilePop * 0.08})`,
                  borderRadius: 22,
                  backgroundColor: bg,
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  boxShadow: '6px 6px 0px rgba(24, 22, 17, 0.88)',
                  padding: isVertical ? '20px 20px 18px 20px' : '24px 26px 22px 26px',
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between',
                  gap: 10,
                  minHeight: isVertical ? 186 : 196,
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8 }}>
                  <span
                    style={{
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: isVertical ? 14 : 16,
                      fontWeight: 800,
                      letterSpacing: '0.04em',
                      color: '#334155',
                    }}
                  >
                    {item.label}
                  </span>
                  <span
                    style={{
                      width: 11,
                      height: 11,
                      borderRadius: '50%',
                      backgroundColor: accent,
                      border: `1.5px solid ${EDITORIAL_COLORS.borderInk}`,
                      flexShrink: 0,
                    }}
                  />
                </div>

                <div
                  style={{
                    fontFamily: EDITORIAL_FONTS.display,
                    fontSize: isVertical ? 54 : 64,
                    fontWeight: 900,
                    lineHeight: 1.0,
                    letterSpacing: '-0.02em',
                    color: accent,
                    whiteSpace: 'nowrap',
                  }}
                >
                  {item.value}
                </div>

                {item.note && (
                  <div
                    style={{
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: isVertical ? 13 : 15,
                      fontWeight: 700,
                      color: '#475569',
                    }}
                  >
                    {item.note}
                  </div>
                )}
              </div>
            );
          })}
        </div>

        {/* Crisp Footer Bar */}
        <div
          style={{
            padding: '12px 18px',
            borderRadius: 14,
            backgroundColor: '#0F172A',
            border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: isVertical ? 15 : 17,
            fontWeight: 700,
            color: '#F8FAFC',
            textAlign: 'center',
          }}
        >
          {subtitle}
        </div>
      </div>
    </AbsoluteFill>
  );
};
