import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface StepProgressRailProps {
  currentStep: number;
  totalSteps: number;
  label?: string;
  accent?: string;
}

/**
 * Compact safe-zone step indicator ("STEP 2 OF 4") pinned at top-left (x=48px, y=120px on 9:16),
 * clearing YouTube Shorts / Instagram Reels top UI (y <= 108px), right action rail (x >= 948px),
 * and KineticCaptionPill with zero collisions.
 */
export const StepProgressRail: React.FC<StepProgressRailProps> = ({
  currentStep,
  totalSteps,
  label,
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 1);
  const op = fastOpacity(frame, 0, 4);

  const safeTotal = Math.max(1, Math.min(8, Math.round(totalSteps)));
  const safeCurrent = Math.max(1, Math.min(safeTotal, Math.round(currentStep)));
  const activePulse = 0.72 + 0.28 * Math.sin(frame * 0.25);

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 66 }}>
      <div
        style={{
          position: 'absolute',
          left: isVertical ? 48 : 64,
          top: isVertical ? 120 : 34,
          opacity: op,
          transform: `translateY(${(1 - pop) * -8}px) scale(${0.95 + pop * 0.05})`,
        }}
      >
        <div
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: 14,
            padding: '10px 20px',
            borderRadius: 999,
            backgroundColor: 'rgba(15, 23, 42, 0.93)',
            border: '2px solid rgba(255, 255, 255, 0.22)',
            boxShadow: '0 8px 20px rgba(15, 23, 42, 0.26)',
          }}
        >
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              letterSpacing: 0.7,
              color: '#F8FAFC',
              whiteSpace: 'nowrap',
            }}
          >
            STEP {safeCurrent} OF {safeTotal}
            {label ? ` · ${label.toUpperCase()}` : ''}
          </span>

          <div style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
            {Array.from({ length: safeTotal }).map((_, idx) => {
              const stepNum = idx + 1;
              const isDone = stepNum < safeCurrent;
              const isActive = stepNum === safeCurrent;
              return (
                <span
                  key={stepNum}
                  style={{
                    width: isActive ? 26 : 12,
                    height: 10,
                    borderRadius: 999,
                    backgroundColor: isDone || isActive ? accent : 'rgba(248, 250, 252, 0.24)',
                    opacity: isActive ? activePulse : 1,
                  }}
                />
              );
            })}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
