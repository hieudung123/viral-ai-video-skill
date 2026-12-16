import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS } from '../core';

export interface ProgressBarProps {
  color?: string;
  heightPx?: number;
}

export const ProgressBar: React.FC<ProgressBarProps> = ({
  color = EDITORIAL_COLORS.accentBlue,
  heightPx = 6,
}) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const pct = Math.min(100, Math.max(0, (frame / Math.max(1, durationInFrames - 1)) * 100));

  return (
    <div
      style={{
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        height: heightPx,
        backgroundColor: 'rgba(24, 22, 17, 0.12)',
        zIndex: 99,
      }}
    >
      <div
        style={{
          width: `${pct}%`,
          height: '100%',
          backgroundColor: color,
        }}
      />
    </div>
  );
};
