import React from 'react';
import { EDITORIAL_COLORS } from '../core';
import type { TimelineData } from '../core';
import { BasePresetComposition } from './BasePresetRenderer';

/**
 * 16:9 Long-Form Documentary Tutorial Preset:
 * - Two-Zone audio mixer (energetic intro -> calm teaching bed)
 * - Zero burned-in captions
 */
export const DeepTutorial16x9Preset: React.FC<{ timeline: TimelineData }> = ({ timeline }) => (
  <BasePresetComposition
    timeline={timeline}
    styleOptions={{
      canvasBg: EDITORIAL_COLORS.bgWhite,
      progressColor: EDITORIAL_COLORS.accentBlue,
      showCaptions: false,
      twoZoneLongForm: true,
      introEndSec: 35,
    }}
  />
);
