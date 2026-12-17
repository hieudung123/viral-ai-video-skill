import React from 'react';
import { AbsoluteFill, Sequence } from 'remotion';
import {
  AudioWaveformPill,
  BentoStatGrid,
  ChecklistReceiptCard,
  KeyboardShortcutBadge,
  LiveBrowserFrame,
  NotificationToastStack,
  PricingSavingsReceipt,
  ProgressBar,
  SourceCitationBadge,
} from '../components';
import { EDITORIAL_COLORS } from '../core';

/**
 * Self-contained 17-second (510f @ 30fps, 1080x1920) Remotion Studio 9:16 Showcase Reel
 * demonstrating our 8 flagship 9.9/10 vertical editorial primitives (ChecklistReceiptCard,
 * NotificationToastStack, KeyboardShortcutBadge, LiveBrowserFrame, AudioWaveformPill,
 * SourceCitationBadge, BentoStatGrid, PricingSavingsReceipt) with zero external media dependencies.
 */
export const ShowcaseReel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: EDITORIAL_COLORS.bgPaper }}>
      {/* Scene 1 (0..59): Checklist Receipt Card */}
      <Sequence from={0} durationInFrames={60}>
        <ChecklistReceiptCard />
      </Sequence>

      {/* Scene 2 (60..119): Notification Toast Stack */}
      <Sequence from={60} durationInFrames={60}>
        <NotificationToastStack />
      </Sequence>

      {/* Scene 3 (120..179): Tactile Keyboard Shortcut Badge */}
      <Sequence from={120} durationInFrames={60}>
        <KeyboardShortcutBadge />
      </Sequence>

      {/* Scene 4 (180..269): Live Browser Frame (URL typing + 1.5x zoom + click ripple + brief) */}
      <Sequence from={180} durationInFrames={90}>
        <LiveBrowserFrame />
      </Sequence>

      {/* Scene 5 (270..329): Audio Waveform Pill */}
      <Sequence from={270} durationInFrames={60}>
        <AudioWaveformPill />
      </Sequence>

      {/* Scene 6 (330..389): Source Citation Badge (Anti-Slop Receipt + Caveat) */}
      <Sequence from={330} durationInFrames={60}>
        <SourceCitationBadge />
      </Sequence>

      {/* Scene 7 (390..449): 2x2 Bento Stat Grid */}
      <Sequence from={390} durationInFrames={60}>
        <BentoStatGrid />
      </Sequence>

      {/* Scene 8 (450..509): Pricing Savings Receipt (Free Stack Comparison) */}
      <Sequence from={450} durationInFrames={60}>
        <PricingSavingsReceipt />
      </Sequence>

      <ProgressBar color={EDITORIAL_COLORS.accentBlue} />
    </AbsoluteFill>
  );
};
