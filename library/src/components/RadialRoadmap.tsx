import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, PASTEL_SWATCHES, fastOpacity, snappyPop } from '../core';

export interface RadialRoadmapProps {
  title?: string;
  steps?: string[];
  activeStep?: number; // 1-indexed, 0 = overview
  detailText?: string;
}

const DEFAULT_STEPS = ['Capture Input', 'Clean Structure', 'Run Prompt', 'Verify Output', 'Export & Reuse'];

export const RadialRoadmap: React.FC<RadialRoadmapProps> = ({
  title = 'Workflow Roadmap',
  steps = DEFAULT_STEPS,
  activeStep = 0,
  detailText,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const enter = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const isHorizontal = width > height;
  const hasDetailPanel = isHorizontal && activeStep > 0;

  // Scale radial wheel 1.4x larger and shift left when showing active-step detail panel
  const radius = isHorizontal ? (hasDetailPanel ? 290 : 340) : 310;
  const cx = hasDetailPanel ? width * 0.36 : width / 2;
  const cy = height / 2 + (isHorizontal ? 44 : 20);
  const nodeW = isHorizontal ? 310 : 270;

  const activeLabel = activeStep > 0 ? steps[Math.min(steps.length - 1, activeStep - 1)] : '';

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgWhite,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        overflow: 'hidden',
        opacity: op,
      }}
    >
      <div
        style={{
          position: 'absolute',
          top: isHorizontal ? 42 : 160,
          left: 64,
          right: 64,
          textAlign: hasDetailPanel ? 'left' : 'center',
          fontFamily: EDITORIAL_FONTS.display,
          fontSize: isHorizontal ? 54 : 52,
          fontWeight: 800,
          color: EDITORIAL_COLORS.ink,
        }}
      >
        {title}
      </div>

      <svg width={width} height={height} style={{ position: 'absolute', inset: 0 }}>
        <circle
          cx={cx}
          cy={cy}
          r={radius}
          fill="none"
          stroke={EDITORIAL_COLORS.borderInk}
          strokeWidth={5}
          strokeDasharray="16 12"
          opacity={0.22}
        />
        {steps.map((_, idx) => {
          const angle = (idx / steps.length) * Math.PI * 2 - Math.PI / 2;
          const x = cx + Math.cos(angle) * radius;
          const y = cy + Math.sin(angle) * radius;
          const isActive = activeStep === 0 || activeStep === idx + 1;
          return (
            <line
              key={`line-${idx}`}
              x1={cx}
              y1={cy}
              x2={x}
              y2={y}
              stroke={isActive ? EDITORIAL_COLORS.borderInk : EDITORIAL_COLORS.inkMuted}
              strokeWidth={isActive ? 4 : 2}
              opacity={isActive ? 0.65 : 0.25}
            />
          );
        })}
      </svg>

      {/* Center hub */}
      <div
        style={{
          position: 'absolute',
          left: cx - 120,
          top: cy - 120,
          width: 240,
          height: 240,
          borderRadius: '50%',
          backgroundColor: EDITORIAL_COLORS.ink,
          color: EDITORIAL_COLORS.inkLight,
          border: `5px solid ${EDITORIAL_COLORS.bgWhite}`,
          boxShadow: '0 14px 36px rgba(24, 22, 17, 0.28)',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          transform: `scale(${0.9 + enter * 0.1})`,
          fontFamily: EDITORIAL_FONTS.extended,
          fontWeight: 800,
          fontSize: 32,
          textAlign: 'center',
        }}
      >
        <span>{activeStep > 0 ? `STEP ${activeStep}` : `${steps.length} STEPS`}</span>
      </div>

      {/* Step nodes (inactive nodes stay cleanly readable at 0.54 opacity) */}
      {steps.map((label, idx) => {
        const angle = (idx / steps.length) * Math.PI * 2 - Math.PI / 2;
        const x = cx + Math.cos(angle) * radius;
        const y = cy + Math.sin(angle) * radius;
        const isActive = activeStep === 0 || activeStep === idx + 1;
        const nodeEnter = snappyPop(frame, fps, idx * 2);
        const bg = isActive ? PASTEL_SWATCHES[idx % PASTEL_SWATCHES.length] : EDITORIAL_COLORS.surfaceMuted;

        return (
          <div
            key={label}
            style={{
              position: 'absolute',
              left: x - nodeW / 2,
              top: y - 50,
              width: nodeW,
              minHeight: 100,
              padding: '16px 20px',
              borderRadius: 20,
              backgroundColor: bg,
              border: `3.5px solid ${isActive ? EDITORIAL_COLORS.borderInk : '#94A3B8'}`,
              boxShadow: isActive ? '8px 8px 0px rgba(24, 22, 17, 0.88)' : 'none',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              textAlign: 'center',
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 27,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
              opacity: isActive ? 1.0 : 0.54,
              transform: `scale(${0.92 + nodeEnter * 0.08})`,
            }}
          >
            {idx + 1}. {label}
          </div>
        );
      })}

      {/* Right-side Active Step Detail Card on 16:9 active-step chapters */}
      {hasDetailPanel && (
        <div
          style={{
            position: 'absolute',
            right: 76,
            top: '50%',
            transform: `translateY(-50%) scale(${0.94 + enter * 0.06})`,
            width: 560,
            borderRadius: 28,
            backgroundColor: EDITORIAL_COLORS.bgWhite,
            border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.9)',
            padding: '44px 44px',
            display: 'flex',
            flexDirection: 'column',
            gap: 22,
          }}
        >
          <span
            style={{
              alignSelf: 'flex-start',
              padding: '8px 20px',
              borderRadius: 999,
              backgroundColor: PASTEL_SWATCHES[(activeStep - 1) % PASTEL_SWATCHES.length],
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 20,
              fontWeight: 700,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            ACTIVE MODULE • {activeStep} OF {steps.length}
          </span>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 44,
              fontWeight: 800,
              lineHeight: 1.18,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {activeLabel}
          </div>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: 26,
              lineHeight: 1.45,
              color: EDITORIAL_COLORS.inkMuted,
            }}
          >
            {detailText || 'Follow this step to keep your workspace fast, clean, and fully repeatable.'}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
