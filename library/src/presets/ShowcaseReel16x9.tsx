import React from 'react';
import { AbsoluteFill, Sequence } from 'remotion';
import {
  BentoStatGrid,
  ChapterTitleSlate,
  EndScreenBingeCard,
  LiveBrowserFrame,
  PricingSavingsReceipt,
  ProgressBar,
  SplitComparisonTable,
} from '../components';
import { EDITORIAL_COLORS } from '../core';

/**
 * Self-contained 13-second (390f @ 30fps, 1920x1080) Remotion Studio Long-Form Showcase Reel
 * demonstrating our flagship 16:9 editorial primitives (ChapterTitleSlate, LiveBrowserFrame,
 * BentoStatGrid, SplitComparisonTable, PricingSavingsReceipt, EndScreenBingeCard) with ZERO
 * burned-in captions (LF01) and zero external media dependencies.
 */
export const ShowcaseReel16x9: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: EDITORIAL_COLORS.bgPaper }}>
      {/* Scene 1 (0..59): 16:9 Chapter Title Slate */}
      <Sequence from={0} durationInFrames={60}>
        <ChapterTitleSlate
          chapterNumber={1}
          title="Replace 3 Paid Apps in One Browser Tab"
          subtitle="Live 10-minute walkthrough · Zero installs or API keys"
        />
      </Sequence>

      {/* Scene 2 (60..149): 16:9 Live Browser Frame (URL typing + 1.5x zoom + click ripple + brief) */}
      <Sequence from={60} durationInFrames={90}>
        <LiveBrowserFrame />
      </Sequence>

      {/* Scene 3 (150..209): 16:9 2x2 Bento KPI Summary Grid */}
      <Sequence from={150} durationInFrames={60}>
        <BentoStatGrid />
      </Sequence>

      {/* Scene 4 (210..269): 16:9 Split Comparison Table */}
      <Sequence from={210} durationInFrames={60}>
        <SplitComparisonTable />
      </Sequence>

      {/* Scene 5 (270..329): 16:9 Pricing Savings Receipt (Dark Editorial Mode) */}
      <Sequence from={270} durationInFrames={60}>
        <PricingSavingsReceipt theme="dark" />
      </Sequence>

      {/* Scene 6 (330..389): 16:9 Native YouTube End-Screen Binge Card */}
      <Sequence from={330} durationInFrames={60}>
        <EndScreenBingeCard />
      </Sequence>

      <ProgressBar color={EDITORIAL_COLORS.accentBlue} />
    </AbsoluteFill>
  );
};
