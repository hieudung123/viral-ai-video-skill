import React from 'react';
import { EDITORIAL_COLORS } from '../core';
import type { TimelineData } from '../core';
import { BasePresetComposition } from './BasePresetRenderer';

export const WorkflowWalkthroughPreset: React.FC<{ timeline: TimelineData }> = ({ timeline }) => (
  <BasePresetComposition
    timeline={timeline}
    styleOptions={{
      canvasBg: EDITORIAL_COLORS.bgPaper,
      progressColor: EDITORIAL_COLORS.accentMint,
      showCaptions: true,
    }}
  />
);
