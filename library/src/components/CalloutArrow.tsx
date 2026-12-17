import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface CalloutArrowProps {
  /** Target focal point X in canvas pixels (e.g. button or prompt box). */
  targetX: number;
  /** Target focal point Y in canvas pixels. */
  targetY: number;
  /** Optional starting point X for the curved arrow tail. */
  fromX?: number;
  /** Optional starting point Y for the curved arrow tail. */
  fromY?: number;
  /** Optional short label badge near the arrow tail. */
  label?: string;
  /** Accent color for the arrow stroke and pulsing ring. */
  accent?: string;
  /** Delay in frames before springing in. */
  delayFrames?: number;
}

/**
 * Spring-animated curved SVG pointer arrow + pulsing concentric spotlight ring
 * to guide viewer eyes cleanly onto a UI button, prompt box, or proof metric.
 */
export const CalloutArrow: React.FC<CalloutArrowProps> = ({
  targetX,
  targetY,
  fromX,
  fromY,
  label,
  accent = '#2563EB',
  delayFrames = 6,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();

  if (frame < delayFrames) return null;

  const localFrame = frame - delayFrames;
  const pop = snappyPop(localFrame, fps, 0);
  const op = fastOpacity(localFrame, 0, 4);

  const startX = fromX ?? Math.max(96, targetX - 210);
  const startY = fromY ?? Math.max(200, targetY - 170);

  // Smooth quadratic Bezier control point arching gracefully toward target
  const ctrlX = (startX + targetX) * 0.5 + (targetY >= startY ? 48 : -48);
  const ctrlY = Math.min(startY, targetY) - 42;

  const pathD = `M ${startX} ${startY} Q ${ctrlX} ${ctrlY} ${targetX} ${targetY}`;
  const approxLen = Math.hypot(targetX - startX, targetY - startY) * 1.25;
  const dashOffset = approxLen * (1 - Math.min(1, pop));

  // Arrowhead angle along tangent at t=1 (from control point to target)
  const angleRad = Math.atan2(targetY - ctrlY, targetX - ctrlX);
  const headLen = 22;
  const spread = 0.52;
  const hx1 = targetX - headLen * Math.cos(angleRad - spread);
  const hy1 = targetY - headLen * Math.sin(angleRad - spread);
  const hx2 = targetX - headLen * Math.cos(angleRad + spread);
  const hy2 = targetY - headLen * Math.sin(angleRad + spread);

  // Subtle concentric ring pulse
  const pulsePhase = (localFrame % 24) / 24;
  const ringRadius = 22 + pulsePhase * 28;
  const ringOpacity = (1 - pulsePhase) * 0.72 * op;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 75 }}>
      <svg
        width={width}
        height={height}
        viewBox={`0 0 ${width} ${height}`}
        style={{ position: 'absolute', inset: 0, overflow: 'visible' }}
      >
        {/* Outer pulsing spotlight ring */}
        <circle
          cx={targetX}
          cy={targetY}
          r={ringRadius}
          fill="none"
          stroke={accent}
          strokeWidth={4}
          opacity={ringOpacity}
        />
        {/* Crisp inner target ring */}
        <circle
          cx={targetX}
          cy={targetY}
          r={18 * Math.min(1, pop)}
          fill="rgba(37, 99, 235, 0.14)"
          stroke={accent}
          strokeWidth={4}
          opacity={op}
        />

        {/* Ink outline behind curved arrow for high legibility on any background */}
        <path
          d={pathD}
          fill="none"
          stroke="#FFFFFF"
          strokeWidth={12}
          strokeLinecap="round"
          strokeDasharray={approxLen}
          strokeDashoffset={dashOffset}
          opacity={op * 0.92}
        />
        <path
          d={pathD}
          fill="none"
          stroke={accent}
          strokeWidth={7}
          strokeLinecap="round"
          strokeDasharray={approxLen}
          strokeDashoffset={dashOffset}
          opacity={op}
        />

        {/* Crisp arrowhead */}
        <polyline
          points={`${hx1},${hy1} ${targetX},${targetY} ${hx2},${hy2}`}
          fill="none"
          stroke="#FFFFFF"
          strokeWidth={11}
          strokeLinecap="round"
          strokeLinejoin="round"
          opacity={pop > 0.65 ? op : 0}
        />
        <polyline
          points={`${hx1},${hy1} ${targetX},${targetY} ${hx2},${hy2}`}
          fill="none"
          stroke={accent}
          strokeWidth={6.5}
          strokeLinecap="round"
          strokeLinejoin="round"
          opacity={pop > 0.65 ? op : 0}
        />
      </svg>

      {label && (
        <div
          style={{
            position: 'absolute',
            left: Math.max(48, Math.min(width - 360, startX - 24)),
            top: Math.max(185, startY - 58),
            opacity: op,
            transform: `scale(${0.92 + pop * 0.08})`,
            padding: '8px 18px',
            borderRadius: 999,
            backgroundColor: accent,
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '4px 4px 0px rgba(24, 22, 17, 0.85)',
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 19,
            fontWeight: 800,
            color: '#FFFFFF',
            whiteSpace: 'nowrap',
          }}
        >
          {label}
        </div>
      )}
    </AbsoluteFill>
  );
};
