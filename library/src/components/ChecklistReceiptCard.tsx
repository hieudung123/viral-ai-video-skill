import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ReceiptItem {
  label: string;
  tag?: string;
}

export interface ChecklistReceiptCardProps {
  receiptCode?: string;
  title?: string;
  items?: ReceiptItem[];
  totalLeft?: string;
  totalRight?: string;
  saveBadge?: string;
  accent?: string;
}

const DEFAULT_ITEMS: ReceiptItem[] = [
  { label: 'Open 1 free browser workspace tab', tag: '10 SEC' },
  { label: 'Drop raw voice memo or PDF file', tag: '15 SEC' },
  { label: 'Paste 3-line plain-English prompt', tag: '20 SEC' },
  { label: 'Export clean 1-page action brief', tag: '10 SEC' },
];

/**
 * Tactile editorial paper-receipt checklist card with sequential animated emerald
 * checkmarks, perforated receipt dividers, serrated bottom edge, and a pop-in
 * "📌 SCREENSHOT THIS" save-trigger badge strictly inside 9:16 and 16:9 safe zones.
 */
export const ChecklistReceiptCard: React.FC<ChecklistReceiptCardProps> = ({
  receiptCode = 'RECEIPT #042 · QUICK CHECKLIST',
  title = '60-Second Free AI Setup',
  items = DEFAULT_ITEMS,
  totalLeft = 'TOTAL: 55 SEC',
  totalRight = 'COST: $0.00',
  saveBadge = '📌 SCREENSHOT THIS',
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const itemStartBase = 10;
  const itemStagger = 11;
  const badgeFrame = itemStartBase + items.length * itemStagger + 4;
  const badgePop = frame >= badgeFrame ? snappyPop(frame - badgeFrame, fps, 0) : 0;
  const badgeOp = frame >= badgeFrame ? fastOpacity(frame - badgeFrame, 0, 5) : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '190px 132px 460px 56px' : '84px 140px 130px 140px',
      }}
    >
      <div
        style={{
          position: 'relative',
          width: '100%',
          maxWidth: isVertical ? 880 : 1380,
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          filter: 'drop-shadow(12px 12px 0px rgba(24, 22, 17, 0.90))',
        }}
      >
        {/* Main Paper Receipt Body */}
        <div
          style={{
            backgroundColor: '#FFFDF7',
            borderTopLeftRadius: 26,
            borderTopRightRadius: 26,
            borderTop: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
            borderLeft: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
            borderRight: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: isVertical ? '38px 36px 28px 36px' : '44px 54px 32px 54px',
            display: 'flex',
            flexDirection: 'column',
            gap: 20,
          }}
        >
          {/* Top Receipt Metadata + Save Badge */}
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, flexWrap: 'wrap' }}>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 17,
                fontWeight: 800,
                letterSpacing: 0.8,
                color: EDITORIAL_COLORS.inkMuted,
              }}
            >
              {receiptCode}
            </span>
            <span
              style={{
                opacity: badgeOp,
                transform: `scale(${0.88 + badgePop * 0.12})`,
                padding: '7px 18px',
                borderRadius: 999,
                backgroundColor: '#FDE047',
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                boxShadow: '3px 3px 0px rgba(24, 22, 17, 0.85)',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 16,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
                whiteSpace: 'nowrap',
              }}
            >
              {saveBadge}
            </span>
          </div>

          {/* Title */}
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 42 : 48,
              fontWeight: 900,
              lineHeight: 1.12,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {title}
          </div>

          {/* Perforated Divider */}
          <div style={{ borderTop: '2.5px dashed #94A3B8', width: '100%' }} />

          {/* Sequential Checklist Rows */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            {items.map((item, idx) => {
              const rf = itemStartBase + idx * itemStagger;
              const local = Math.max(0, frame - rf);
              const rPop = frame >= rf ? snappyPop(local, fps, 0) : 0;
              const rOp = frame >= rf ? fastOpacity(local, 0, 4) : 0;
              const isChecked = frame >= rf + 4;
              const checkPop = isChecked ? snappyPop(frame - (rf + 4), fps, 0) : 0;

              return (
                <div
                  key={idx}
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'space-between',
                    gap: 14,
                    padding: isVertical ? '16px 18px' : '18px 24px',
                    borderRadius: 16,
                    backgroundColor: isChecked ? '#ECFDF5' : '#FFFFFF',
                    border: `2px solid ${isChecked ? EDITORIAL_COLORS.borderInk : '#CBD5E1'}`,
                    opacity: rOp,
                    transform: `translateY(${(1 - rPop) * 10}px)`,
                  }}
                >
                  <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
                    <span
                      style={{
                        width: 34,
                        height: 34,
                        borderRadius: 10,
                        backgroundColor: isChecked ? accent : '#F1F5F9',
                        border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                        display: 'inline-flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontFamily: EDITORIAL_FONTS.mono,
                        fontSize: 19,
                        fontWeight: 900,
                        color: '#064E3B',
                        transform: isChecked ? `scale(${0.86 + checkPop * 0.14})` : 'scale(1)',
                        flexShrink: 0,
                      }}
                    >
                      {isChecked ? '✓' : String(idx + 1)}
                    </span>
                    <span
                      style={{
                        fontFamily: EDITORIAL_FONTS.display,
                        fontSize: isVertical ? 25 : 28,
                        fontWeight: 700,
                        color: EDITORIAL_COLORS.ink,
                      }}
                    >
                      {item.label}
                    </span>
                  </div>

                  {item.tag && (
                    <span
                      style={{
                        fontFamily: EDITORIAL_FONTS.mono,
                        fontSize: 16,
                        fontWeight: 800,
                        color: '#065F46',
                        whiteSpace: 'nowrap',
                      }}
                    >
                      {item.tag}
                    </span>
                  )}
                </div>
              );
            })}
          </div>

          {/* Perforated Divider */}
          <div style={{ borderTop: '2.5px dashed #94A3B8', width: '100%' }} />

          {/* Receipt Totals Footer */}
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 22 : 25,
              fontWeight: 900,
              color: EDITORIAL_COLORS.ink,
              letterSpacing: 0.6,
            }}
          >
            <span>{totalLeft}</span>
            <span
              style={{
                padding: '6px 16px',
                borderRadius: 10,
                backgroundColor: accent,
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              }}
            >
              {totalRight}
            </span>
          </div>
        </div>

        {/* Crisp Serrated Sawtooth Receipt Bottom Edge */}
        <svg
          width="100%"
          height="22"
          viewBox="0 0 880 22"
          preserveAspectRatio="none"
          style={{ display: 'block' }}
        >
          <path
            d="M0,0 L880,0 L880,6 L858,20 L836,6 L814,20 L792,6 L770,20 L748,6 L726,20 L704,6 L682,20 L660,6 L638,20 L616,6 L594,20 L572,6 L550,20 L528,6 L506,20 L484,6 L462,20 L440,6 L418,20 L396,6 L374,20 L352,6 L330,20 L308,6 L286,20 L264,6 L242,20 L220,6 L198,20 L176,6 L154,20 L132,6 L110,20 L88,6 L66,20 L44,6 L22,20 L0,6 Z"
            fill="#FFFDF7"
          />
          <polyline
            points="0,6 22,20 44,6 66,20 88,6 110,20 132,6 154,20 176,6 198,20 220,6 242,20 264,6 286,20 308,6 330,20 352,6 374,20 396,6 418,20 440,6 462,20 484,6 506,20 528,6 550,20 572,6 594,20 616,6 638,20 660,6 682,20 704,6 726,20 748,6 770,20 792,6 814,20 836,6 858,20 880,6"
            fill="none"
            stroke={EDITORIAL_COLORS.borderInk}
            strokeWidth="3.5"
            strokeLinejoin="round"
          />
        </svg>
      </div>
    </AbsoluteFill>
  );
};
