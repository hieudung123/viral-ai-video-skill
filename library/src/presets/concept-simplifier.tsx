import React from 'react';
import { EDITORIAL_COLORS } from '../core';
import type { TimelineData } from '../core';
import { BasePresetComposition } from './BasePresetRenderer';

export const ConceptSimplifierPreset: React.FC<{ timeline: TimelineData }> = ({ timeline }) => (
  <BasePresetComposition
    timeline={timeline}
    styleOptions={{
      canvasBg: EDITORIAL_COLORS.bgWhite,
      progressColor: EDITORIAL_COLORS.ink,
      showCaptions: true,
    }}
  />
);
