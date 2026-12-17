import React from 'react';
import { AbsoluteFill, Sequence } from 'remotion';
import {
  BeforeAfterWipe,
  CalloutArrow,
  ChecklistReceiptCard,
  KeyboardShortcutBadge,
  NotificationToastStack,
  NumberCounterCard,
  ProgressBar,
  PromptCopyCard,
  SplitComparisonTable,
  StepProgressRail,
} from '../components';
import { EDITORIAL_COLORS } from '../core';

/**
 * Self-contained 12-second (360f @ 30fps, 1080x1920) Remotion Studio Showcase Reel
 * demonstrating our flagship custom editorial motion primitives with zero external media dependencies.
 */
export const ShowcaseReel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: EDITORIAL_COLORS.bgPaper }}>
      <Sequence from={0} durationInFrames={60}>
        <BeforeAfterWipe />
        <CalloutArrow
          targetX={690}
          targetY={1038}
          fromX={270}
          fromY={1355}
          label="1-CLICK EXPORT"
          delayFrames={32}
        />
      </Sequence>

      <Sequence from={60} durationInFrames={60}>
        <NumberCounterCard />
        <StepProgressRail currentStep={2} totalSteps={6} label="PROOF" />
      </Sequence>

      <Sequence from={120} durationInFrames={60}>
        <PromptCopyCard />
      </Sequence>

      <Sequence from={180} durationInFrames={60}>
        <SplitComparisonTable />
      </Sequence>

      <Sequence from={240} durationInFrames={60}>
        <ChecklistReceiptCard />
      </Sequence>

      <Sequence from={300} durationInFrames={60}>
        <NotificationToastStack />
      </Sequence>

      <Sequence from={360} durationInFrames={60}>
        <KeyboardShortcutBadge />
      </Sequence>

      <ProgressBar color={EDITORIAL_COLORS.accentBlue} />
    </AbsoluteFill>
  );
};
