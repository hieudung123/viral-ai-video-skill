import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface PaidStackItem {
  name: string;
  category?: string;
  monthlyPrice: number;
  priceLabel?: string;
}

export interface PricingSavingsReceiptProps {
  kicker?: string;
  title?: string;
  subtitle?: string;
  items?: PaidStackItem[];
  freeStackTitle?: string;
  freeStackSubtitle?: string;
  freePriceLabel?: string;
  savingsBadge?: string;
  theme?: 'light' | 'dark';
  accent?: string;
  exitDurationFrames?: number;
}

const DEFAULT_ITEMS: PaidStackItem[] = [
  { name: 'Tool A · Writing Assistant', category: 'DOCS', monthlyPrice: 20 },
  { name: 'Tool B · Meeting Notes', category: 'AUDIO', monthlyPrice: 15 },
  { name: 'Tool C · Research Search', category: 'WEB', monthlyPrice: 20 },
  { name: 'Tool D · Slide Builder', category: 'DECKS', monthlyPrice: 15 },
];

function formatMoney(val: number): string {
  return Number.isInteger(val) ? `$${val}` : `$${val.toFixed(2)}`;
}

/**
 * Editorial subscription-stack savings receipt (`SAVINGS_RECEIPT`) for free-tool-hack
 * workflows. Renders 3–4 paid monthly tools with animated red strike-throughs collapsing
 * into a "$0/mo Free Stack" summary card and annual savings stamp ("Save $840/yr").
 * Safe-zone aware in both 9:16 Shorts (x: 48–948px, y: 220–1455px) and 16:9 Long-Form
 * (1920x1080, zero burned-in captions).
 */
export const PricingSavingsReceipt: React.FC<PricingSavingsReceiptProps> = ({
  kicker = 'FREE STACK AUDIT',
  title = 'Replace 4 Paid Monthly Tools',
  subtitle = 'Same daily output · Zero recurring card charges',
  items = DEFAULT_ITEMS,
  freeStackTitle = 'Free Stack',
  freeStackSubtitle = 'Free Alternative · 1 browser tab',
  freePriceLabel = '$0/mo',
  savingsBadge,
  theme = 'light',
  accent = EDITORIAL_COLORS.accentMint,
  exitDurationFrames = 8,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;
  const isDark = theme === 'dark';

  const list = (items && items.length > 0 ? items : DEFAULT_ITEMS).slice(0, 4);
  const totalMonthly = list.reduce((sum, item) => sum + (Number.isFinite(item.monthlyPrice) ? item.monthlyPrice : 0), 0);
  const totalAnnual = Math.round(totalMonthly * 12);
  const resolvedSavingsBadge = savingsBadge || `Save ${formatMoney(totalAnnual)}/yr`;

  // Crisp pop-in + gentle retention-safe exit
  const enterPop = snappyPop(frame, fps, 0);
  const enterOp = fastOpacity(frame, 0, 4);
  const exitStart = Math.max(24, durationInFrames - Math.max(6, exitDurationFrames));
  const exitT = interpolate(frame, [exitStart, durationInFrames - 1], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.in(Easing.cubic),
  });
  const cardScale = (0.94 + enterPop * 0.06) * (1 - exitT * 0.04);
  const cardOp = enterOp * (1 - exitT);

  // Staggered paid rows + animated red strike-through timelines
  const rowBase = 4;
  const rowStep = 5;
  const lastStrikeEnd = rowBase + (list.length - 1) * rowStep + 13;

  // Free Stack panel & annual savings stamp reveal
  const summaryStart = Math.min(26, Math.max(18, lastStrikeEnd - 6));
  const summaryPop = frame >= summaryStart ? snappyPop(frame - summaryStart, fps, 0) : 0;
  const summaryOp = frame >= summaryStart ? fastOpacity(frame - summaryStart, 0, 5) : 0;

  const badgeStart = summaryStart + 4;
  const badgePop = frame >= badgeStart ? snappyPop(frame - badgeStart, fps, 0) : 0;
  const badgeOp = frame >= badgeStart ? fastOpacity(frame - badgeStart, 0, 4) : 0;

  const annualCountProg = interpolate(frame, [summaryStart, summaryStart + 14], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  const animatedAnnual = Math.round(totalAnnual * annualCountProg);

  // Palette tokens adapting cleanly to light or dark editorial mode
  const canvasBg = isDark ? EDITORIAL_COLORS.bgDark : EDITORIAL_COLORS.bgPaper;
  const gridColor = isDark ? 'rgba(255, 255, 255, 0.05)' : EDITORIAL_COLORS.gridLine;
  const cardBg = isDark ? '#181A20' : '#FFFDF7';
  const cardBorder = isDark ? 'rgba(248, 250, 252, 0.24)' : EDITORIAL_COLORS.borderInk;
  const cardShadow = isDark ? '12px 12px 0px rgba(0, 0, 0, 0.65)' : '12px 12px 0px rgba(24, 22, 17, 0.92)';
  const textMain = isDark ? '#F8FAFC' : EDITORIAL_COLORS.ink;
  const textMuted = isDark ? '#94A3B8' : EDITORIAL_COLORS.inkMuted;
  const rowBg = isDark ? '#20232B' : '#FFFFFF';
  const rowStruckBg = isDark ? 'rgba(239, 68, 68, 0.10)' : '#FFF5F5';
  const rowBorder = isDark ? 'rgba(248, 250, 252, 0.16)' : '#CBD5E1';
  const rowStruckBorder = isDark ? 'rgba(248, 113, 113, 0.45)' : '#FCA5A5';
  const dividerColor = isDark ? 'rgba(148, 163, 184, 0.35)' : '#94A3B8';

  const renderPaidRows = () => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: isVertical ? 11 : 13 }}>
      {list.map((item, idx) => {
        const rf = rowBase + idx * rowStep;
        const local = Math.max(0, frame - rf);
        const rPop = frame >= rf ? snappyPop(local, fps, 0) : 0;
        const rOp = frame >= rf ? fastOpacity(local, 0, 4) : 0;

        const strikeStart = rf + 6;
        const strikeProg = interpolate(frame, [strikeStart, strikeStart + 7], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
          easing: Easing.out(Easing.cubic),
        });
        const isStruck = strikeProg > 0.2;
        const priceText = item.priceLabel || `${formatMoney(item.monthlyPrice)}/mo`;

        return (
          <div
            key={idx}
            style={{
              opacity: rOp,
              transform: `translateY(${(1 - rPop) * 10}px)`,
              padding: isVertical ? '13px 16px' : '15px 20px',
              borderRadius: 15,
              backgroundColor: isStruck ? rowStruckBg : rowBg,
              border: `2px solid ${isStruck ? rowStruckBorder : rowBorder}`,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              gap: 12,
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: 11, minWidth: 0 }}>
              <span
                style={{
                  padding: '4px 9px',
                  borderRadius: 8,
                  backgroundColor: isDark ? '#0F172A' : '#F1F5F9',
                  border: `1.5px solid ${isDark ? 'rgba(248,250,252,0.18)' : '#CBD5E1'}`,
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: isVertical ? 12 : 13,
                  fontWeight: 800,
                  color: textMuted,
                  flexShrink: 0,
                }}
              >
                {item.category || `0${idx + 1}`}
              </span>
              <span
                style={{
                  fontFamily: EDITORIAL_FONTS.display,
                  fontSize: isVertical ? 21 : 23,
                  fontWeight: 700,
                  color: isStruck ? textMuted : textMain,
                  whiteSpace: 'nowrap',
                  overflow: 'hidden',
                  textOverflow: 'ellipsis',
                }}
              >
                {item.name}
              </span>
            </div>

            {/* Price Pill with Animated Red Strike-Through */}
            <div
              style={{
                position: 'relative',
                padding: '5px 12px',
                borderRadius: 10,
                backgroundColor: isDark ? 'rgba(239, 68, 68, 0.16)' : '#FFE4E6',
                border: '1.5px solid #F87171',
                flexShrink: 0,
              }}
            >
              <span
                style={{
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: isVertical ? 18 : 20,
                  fontWeight: 900,
                  color: isDark ? '#FCA5A5' : '#991B1B',
                }}
              >
                {priceText}
              </span>
              <div
                style={{
                  position: 'absolute',
                  left: 4,
                  right: 4,
                  top: '50%',
                  height: 3.5,
                  borderRadius: 999,
                  backgroundColor: '#EF4444',
                  transform: `translateY(-50%) scaleX(${strikeProg})`,
                  transformOrigin: 'left center',
                }}
              />
            </div>
          </div>
        );
      })}
    </div>
  );

  const renderFreeSummaryPanel = () => (
    <div
      style={{
        opacity: summaryOp,
        transform: `scale(${0.95 + summaryPop * 0.05})`,
        borderRadius: 20,
        backgroundColor: '#0F172A',
        border: `3px solid ${isDark ? accent : EDITORIAL_COLORS.borderInk}`,
        padding: isVertical ? '18px 20px' : '26px 28px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'space-between',
        gap: isVertical ? 14 : 20,
      }}
    >
      {/* Replaced Total Strip */}
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 10 }}>
        <span
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: isVertical ? 14 : 15,
            fontWeight: 800,
            color: '#94A3B8',
            letterSpacing: '0.04em',
          }}
        >
          PAID STACK TOTAL
        </span>
        <div style={{ position: 'relative', display: 'inline-block' }}>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 20 : 22,
              fontWeight: 900,
              color: '#FCA5A5',
            }}
          >
            {formatMoney(totalMonthly)}/mo
          </span>
          <div
            style={{
              position: 'absolute',
              left: -2,
              right: -2,
              top: '50%',
              height: 3.5,
              borderRadius: 999,
              backgroundColor: '#EF4444',
              transform: 'translateY(-50%)',
            }}
          />
        </div>
      </div>

      {/* 16:9 Editorial Replacement Bridge */}
      {!isVertical && (
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 12,
            padding: '12px 16px',
            borderRadius: 12,
            backgroundColor: '#1E293B',
            border: '1.5px dashed rgba(148, 163, 184, 0.45)',
          }}
        >
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 13,
              fontWeight: 800,
              color: '#CBD5E1',
              letterSpacing: '0.04em',
            }}
          >
            ↓ CONSOLIDATED TO 1 WORKSPACE
          </span>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 14,
              fontWeight: 900,
              color: accent,
              whiteSpace: 'nowrap',
            }}
          >
            -100% BILL
          </span>
        </div>
      )}

      {/* Free Stack Hero Line */}
      <div
        style={{
          borderRadius: 16,
          backgroundColor: 'rgba(16, 185, 129, 0.14)',
          border: `2px solid ${accent}`,
          padding: isVertical ? '14px 16px' : '18px 20px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: 12,
        }}
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 13 : 14,
              fontWeight: 800,
              color: accent,
              letterSpacing: '0.05em',
            }}
          >
            ✓ {freeStackSubtitle}
          </span>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 24 : 28,
              fontWeight: 900,
              color: '#F8FAFC',
            }}
          >
            {freePriceLabel} {freeStackTitle}
          </span>
        </div>

        <span
          style={{
            opacity: badgeOp,
            transform: `scale(${0.86 + badgePop * 0.14}) rotate(-2deg)`,
            padding: isVertical ? '9px 14px' : '11px 18px',
            borderRadius: 12,
            backgroundColor: '#FDE047',
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '4px 4px 0px rgba(0, 0, 0, 0.55)',
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: isVertical ? 17 : 19,
            fontWeight: 900,
            color: EDITORIAL_COLORS.ink,
            whiteSpace: 'nowrap',
            flexShrink: 0,
          }}
        >
          {savingsBadge ? resolvedSavingsBadge : `Save ${formatMoney(animatedAnnual)}/yr`}
        </span>
      </div>
    </div>
  );

  return (
    <AbsoluteFill
      style={{
        backgroundColor: canvasBg,
        backgroundImage: `linear-gradient(${gridColor} 1px, transparent 1px), linear-gradient(90deg, ${gridColor} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        // 9:16 strictly inside universal safe envelope (x: 48..948, y: 220..1455)
        // 16:9 clears top bar (>= 84px) & bottom YouTube scrubber (<= 960px)
        padding: isVertical ? '228px 140px 472px 56px' : '88px 140px 124px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 884 : 1480,
          borderRadius: 28,
          backgroundColor: cardBg,
          border: `3.5px solid ${cardBorder}`,
          boxShadow: cardShadow,
          overflow: 'hidden',
          transform: `scale(${cardScale}) translateY(${exitT * 8}px)`,
          opacity: cardOp,
          display: 'flex',
          flexDirection: 'column',
        }}
      >
        {/* Top Dark-Slate Editorial Receipt Header */}
        <div
          style={{
            backgroundColor: '#0F172A',
            padding: isVertical ? '16px 24px' : '18px 34px',
            borderBottom: `3px solid ${cardBorder}`,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 12,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <span
              style={{
                width: 12,
                height: 12,
                borderRadius: '50%',
                backgroundColor: accent,
                boxShadow: `0 0 0 3px rgba(16, 185, 129, 0.28)`,
                flexShrink: 0,
              }}
            />
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 15 : 17,
                fontWeight: 800,
                letterSpacing: '0.06em',
                color: '#F8FAFC',
              }}
            >
              {kicker}
            </span>
          </div>

          <span
            style={{
              padding: '5px 12px',
              borderRadius: 999,
              backgroundColor: '#1E293B',
              border: '1.5px solid rgba(248, 250, 252, 0.22)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 13,
              fontWeight: 800,
              color: accent,
              whiteSpace: 'nowrap',
            }}
          >
            {list.length} TOOLS → 1 TAB
          </span>
        </div>

        {/* Receipt Body */}
        <div
          style={{
            padding: isVertical ? '22px 24px 24px 24px' : '28px 34px 32px 34px',
            display: 'flex',
            flexDirection: 'column',
            gap: isVertical ? 16 : 22,
          }}
        >
          {/* Headline & Subtitle */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: isVertical ? 36 : 44,
                fontWeight: 900,
                lineHeight: 1.12,
                color: textMain,
              }}
            >
              {title}
            </div>
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: isVertical ? 15 : 17,
                fontWeight: 700,
                color: textMuted,
              }}
            >
              {subtitle}
            </div>
          </div>

          {/* Perforated Divider */}
          <div style={{ borderTop: `2.5px dashed ${dividerColor}`, width: '100%' }} />

          {isVertical ? (
            <>
              {renderPaidRows()}
              <div style={{ borderTop: `2.5px dashed ${dividerColor}`, width: '100%' }} />
              {renderFreeSummaryPanel()}
            </>
          ) : (
            <div style={{ display: 'grid', gridTemplateColumns: '1.25fr 0.95fr', gap: 26, alignItems: 'stretch' }}>
              {renderPaidRows()}
              {renderFreeSummaryPanel()}
            </div>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
