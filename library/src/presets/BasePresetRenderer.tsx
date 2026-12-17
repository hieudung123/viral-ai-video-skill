import React from 'react';
import { AbsoluteFill, OffthreadVideo, Sequence, useCurrentFrame, useVideoConfig } from 'remotion';
import { TwoZoneAudioMixer } from '../audio';
import {
  AudioWaveformPill,
  BeforeAfterWipe,
  BentoStatGrid,
  CalloutArrow,
  ChapterTitleSlate,
  ChecklistReceiptCard,
  ConceptDiagram,
  EndLoop,
  EndScreenBingeCard,
  HighlightSweep,
  HookContextOverlay,
  KeyboardShortcutBadge,
  KineticCaptionPill,
  LiveBrowserFrame,
  NotificationToastStack,
  NumberCounterCard,
  PiPScreencast,
  PlatformSafeZoneOverlay,
  PricingSavingsReceipt,
  ProgressBar,
  PromptCopyCard,
  ProofCard,
  QuoteProofCard,
  RadialRoadmap,
  ResourceDropCard,
  ScreenDemoSpotlight,
  SourceCitationBadge,
  SplitComparisonTable,
  StakesBadge,
  StepProgressRail,
  TalkingHeadSplit,
  TimerCountdownBar,
} from '../components';
import {
  EDITORIAL_COLORS,
  EDITORIAL_FONTS,
  SafeZoneGuides,
  asBool,
  asNum,
  asStr,
  calmPulloutScale,
  punchInSpringScale,
  resolveMediaSrc,
  safeVideoStartFrame,
} from '../core';
import type { ShotItem, TimelineData, TimelineMeta } from '../core';
import { useBundledFonts } from '../styles/loadFonts';

export interface PresetStyleOptions {
  canvasBg: string;
  progressColor: string;
  showCaptions: boolean;
  twoZoneLongForm?: boolean;
  introEndSec?: number;
}

const FullFaceShot: React.FC<{ shot: ShotItem; meta: TimelineMeta; bgColor: string }> = ({
  shot,
  meta,
  bgColor,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const face = resolveMediaSrc(meta, asStr(shot.props.faceMedia), meta.media.faceFile || 'face.mp4');
  const startFrom = safeVideoStartFrame(meta, face.fileName, shot.startFrame, shot.durationFrames, fps, true);
  const scale =
    calmPulloutScale(frame, shot.durationFrames, 1.05, 1.0) *
    punchInSpringScale(shot.startFrame + frame, fps, meta.punchInMarkers);
  const objPos = asStr(shot.props.facePosition) || meta.faceObjectPosition?.full || 'center center';

  if (!face.src) {
    return (
      <AbsoluteFill
        style={{
          backgroundColor: bgColor,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: 72,
          textAlign: 'center',
        }}
      >
        <div
          style={{
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: 52,
            fontWeight: 800,
            color: EDITORIAL_COLORS.ink,
            maxWidth: 920,
            lineHeight: 1.25,
          }}
        >
          {asStr(shot.props.headline) || shot.narration}
        </div>
      </AbsoluteFill>
    );
  }

  return (
    <AbsoluteFill style={{ backgroundColor: bgColor, overflow: 'hidden' }}>
      <OffthreadVideo
        src={face.src}
        muted
        startFrom={startFrom}
        delayRenderTimeoutInMilliseconds={120000}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          objectPosition: objPos,
          transform: `scale(${scale})`,
        }}
      />
    </AbsoluteFill>
  );
};

export const ShotDispatcher: React.FC<{
  shot: ShotItem;
  meta: TimelineMeta;
  canvasBg: string;
}> = ({ shot, meta, canvasBg }) => {
  const t = shot.type.toUpperCase();

  switch (t) {
    case 'SPLIT':
    case 'CONTRARIAN_SPLIT': {
      const rowsRaw = asStr(shot.props.rows);
      const rows = rowsRaw ? rowsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      return (
        <TalkingHeadSplit
          shot={shot}
          meta={meta}
          topHeadline={asStr(shot.props.headline) || asStr(shot.props.title)}
          topSublabel={asStr(shot.props.kicker) || asStr(shot.props.badge)}
          rowsTitle={asStr(shot.props.rowsTitle)}
          rows={rows}
          rowTag={asStr(shot.props.rowTag)}
          splitRatio={asNum(shot.props.splitRatio, 0.5)}
          facePosition={asStr(shot.props.facePosition)}
          screenMedia={asStr(shot.props.media)}
        />
      );
    }

    case 'SCREEN':
    case 'CAROUSEL':
      return (
        <ScreenDemoSpotlight
          shot={shot}
          meta={meta}
          title={asStr(shot.props.title)}
          urlBar={asStr(shot.props.url) || 'workspace.ai/demo'}
          callout={asStr(shot.props.callout) || asStr(shot.props.badge)}
          mockup={asStr(shot.props.mockup) || 'tabs'}
          mediaFile={asStr(shot.props.media)}
          mediaStartSec={asNum(shot.props.mediaStart, 0)}
        />
      );

    case 'HIGHLIGHT_SWEEP':
      return (
        <HighlightSweep
          sourceLabel={asStr(shot.props.source) || 'PRIMARY RECEIPT'}
          headline={asStr(shot.props.headline) || shot.narration}
          highlightPhrase={asStr(shot.props.highlight) || shot.narration.split(' ').slice(0, 4).join(' ')}
          accentColor={asStr(shot.props.accent)}
        />
      );

    case 'CONCEPT_DIAGRAM':
      return (
        <ConceptDiagram
          kicker={asStr(shot.props.kicker) || 'PLAIN-ENGLISH MODEL'}
          title={asStr(shot.props.title) || shot.narration.slice(0, 64)}
          subtitle={asStr(shot.props.subtitle)}
          diagram={asStr(shot.props.diagram) || 'desk-full'}
          beforeTitle={asStr(shot.props.beforeTitle)}
          beforeBody={asStr(shot.props.beforeBody)}
          afterTitle={asStr(shot.props.afterTitle)}
          afterBody={asStr(shot.props.afterBody)}
        />
      );

    case 'PROOF_CARD':
      return (
        <ProofCard
          kicker={asStr(shot.props.kicker) || 'PROOF POINT'}
          metric={asStr(shot.props.metric) || asStr(shot.props.stat) || '3x Faster'}
          title={asStr(shot.props.title) || shot.narration.slice(0, 64)}
          subtitle={asStr(shot.props.subtitle)}
          bar1Label={asStr(shot.props.bar1Label)}
          bar1Val={asStr(shot.props.bar1Val)}
          bar2Label={asStr(shot.props.bar2Label)}
          bar2Val={asStr(shot.props.bar2Val)}
          accentIndex={shot.index}
        />
      );

    case 'RADIAL_ROADMAP': {
      const stepsRaw = asStr(shot.props.steps);
      const steps = stepsRaw ? stepsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      return (
        <RadialRoadmap
          title={asStr(shot.props.title) || 'Workflow Roadmap'}
          chapterLabel={shot.beat.replace(/_/g, ' ')}
          steps={steps}
          activeStep={asNum(shot.props.activeStep, 0)}
          detailText={shot.narration}
        />
      );
    }

    case 'PIP_SCREENCAST':
      return (
        <PiPScreencast
          shot={shot}
          meta={meta}
          showPiP={asBool(shot.props.pip, true)}
          chapterTitle={asStr(shot.props.title) || asStr(shot.props.chapter)}
          artifactCallout={asStr(shot.props.artifact)}
          mockup={asStr(shot.props.mockup) || 'dashboard'}
          mediaFile={asStr(shot.props.media)}
        />
      );

    case 'BEFORE_AFTER_WIPE': {
      const beforeItemsRaw = asStr(shot.props.beforeItems);
      const afterItemsRaw = asStr(shot.props.afterItems);
      const beforeItems = beforeItemsRaw ? beforeItemsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      const afterItems = afterItemsRaw ? afterItemsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      const calloutX = asNum(shot.props.calloutX);
      const calloutY = asNum(shot.props.calloutY);
      return (
        <>
          <BeforeAfterWipe
            title={asStr(shot.props.title) || asStr(shot.props.headline)}
            beforeLabel={asStr(shot.props.beforeLabel)}
            afterLabel={asStr(shot.props.afterLabel)}
            beforeTitle={asStr(shot.props.beforeTitle)}
            afterTitle={asStr(shot.props.afterTitle)}
            beforeItems={beforeItems}
            afterItems={afterItems}
            orientation={asStr(shot.props.orientation) === 'vertical' ? 'vertical' : 'horizontal'}
            accent={asStr(shot.props.accent)}
          />
          {calloutX !== undefined && calloutY !== undefined && (
            <CalloutArrow
              targetX={calloutX}
              targetY={calloutY}
              fromX={asNum(shot.props.calloutFromX)}
              fromY={asNum(shot.props.calloutFromY)}
              label={asStr(shot.props.calloutLabel)}
              accent={asStr(shot.props.calloutAccent) || '#2563EB'}
              delayFrames={asNum(shot.props.calloutDelayFrames, 24)}
            />
          )}
        </>
      );
    }

    case 'NUMBER_COUNTER': {
      const stepCurrent = asNum(shot.props.stepCurrent);
      const stepTotal = asNum(shot.props.stepTotal);
      return (
        <>
          <NumberCounterCard
            kicker={asStr(shot.props.kicker)}
            headline={asStr(shot.props.headline) || asStr(shot.props.title)}
            fromValue={asNum(shot.props.fromValue, 240)}
            toValue={asNum(shot.props.toValue, 0)}
            prefix={asStr(shot.props.prefix) || '$'}
            suffix={asStr(shot.props.suffix) || '/mo'}
            decimals={asNum(shot.props.decimals, 0)}
            beforeLabel={asStr(shot.props.beforeLabel)}
            afterLabel={asStr(shot.props.afterLabel)}
            deltaBadge={asStr(shot.props.deltaBadge)}
            subtext={asStr(shot.props.subtext)}
            accent={asStr(shot.props.accent)}
          />
          {stepCurrent !== undefined && stepTotal !== undefined && (
            <StepProgressRail
              currentStep={stepCurrent}
              totalSteps={stepTotal}
              label={asStr(shot.props.stepLabel)}
              accent={asStr(shot.props.accent)}
            />
          )}
        </>
      );
    }

    case 'END_SCREEN_BINGE': {
      return (
        <EndScreenBingeCard
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          subtext={asStr(shot.props.subtext)}
          nextVideoTitle={asStr(shot.props.nextVideoTitle)}
          nextVideoMeta={asStr(shot.props.nextVideoMeta)}
          subscribeLabel={asStr(shot.props.subscribeLabel)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'QUOTE_PROOF': {
      return (
        <QuoteProofCard
          sourceBadge={asStr(shot.props.sourceBadge)}
          sourceMeta={asStr(shot.props.sourceMeta)}
          quote={asStr(shot.props.quote) || asStr(shot.props.headline)}
          highlight={asStr(shot.props.highlight)}
          statChip={asStr(shot.props.statChip)}
          attribution={asStr(shot.props.attribution)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'PROMPT_COPY': {
      return (
        <PromptCopyCard
          kicker={asStr(shot.props.kicker)}
          title={asStr(shot.props.title) || asStr(shot.props.headline)}
          prompt={asStr(shot.props.prompt)}
          tip={asStr(shot.props.tip)}
          copyLabel={asStr(shot.props.copyLabel)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'SPLIT_COMPARISON': {
      return (
        <SplitComparisonTable
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          leftHeader={asStr(shot.props.leftHeader)}
          rightHeader={asStr(shot.props.rightHeader)}
          winnerSide={asStr(shot.props.winnerSide) === 'left' ? 'left' : 'right'}
          winnerLabel={asStr(shot.props.winnerLabel)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'CHAPTER_SLATE': {
      return (
        <ChapterTitleSlate
          chapterNumber={asNum(shot.props.chapterNumber, 2)}
          totalChapters={asNum(shot.props.totalChapters, 4)}
          title={asStr(shot.props.title) || asStr(shot.props.headline)}
          subtitle={asStr(shot.props.subtitle) || asStr(shot.props.subtext)}
          durationHint={asStr(shot.props.durationHint)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'TIMER_COUNTDOWN': {
      return (
        <TimerCountdownBar
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          targetSeconds={asNum(shot.props.targetSeconds, 30)}
          finishSeconds={asNum(shot.props.finishSeconds, 18)}
          doneBadge={asStr(shot.props.doneBadge)}
          subtext={asStr(shot.props.subtext)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'CHECKLIST_RECEIPT': {
      return (
        <ChecklistReceiptCard
          receiptCode={asStr(shot.props.receiptCode)}
          title={asStr(shot.props.title) || asStr(shot.props.headline)}
          totalLeft={asStr(shot.props.totalLeft)}
          totalRight={asStr(shot.props.totalRight)}
          saveBadge={asStr(shot.props.saveBadge)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'NOTIFICATION_TOAST': {
      return (
        <NotificationToastStack
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          summaryText={asStr(shot.props.summaryText)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'KEYCAP_SHORTCUT': {
      const keysRaw = asStr(shot.props.keys);
      const keys = keysRaw ? keysRaw.split('+').map((k) => k.trim()).filter(Boolean) : undefined;
      return (
        <KeyboardShortcutBadge
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          keys={keys}
          actionLabel={asStr(shot.props.actionLabel)}
          altNote={asStr(shot.props.altNote)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'LIVE_BROWSER': {
      return (
        <LiveBrowserFrame
          url={asStr(shot.props.url)}
          pageTitle={asStr(shot.props.pageTitle) || asStr(shot.props.title)}
          promptText={asStr(shot.props.promptText) || asStr(shot.props.prompt)}
          buttonLabel={asStr(shot.props.buttonLabel)}
          doneLabel={asStr(shot.props.doneLabel)}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'AUDIO_WAVEFORM': {
      return (
        <AudioWaveformPill
          label={asStr(shot.props.label)}
          badge={asStr(shot.props.badge)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          caption={asStr(shot.props.caption)}
          lufsTarget={asNum(shot.props.lufsTarget)}
          barCount={asNum(shot.props.barCount)}
          accent={asStr(shot.props.accent)}
          compact={Boolean(shot.props.compact)}
        />
      );
    }

    case 'SOURCE_CITATION': {
      return (
        <SourceCitationBadge
          badge={asStr(shot.props.badge)}
          sourceLabel={asStr(shot.props.sourceLabel)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          receiptLine={asStr(shot.props.receiptLine)}
          caveat={asStr(shot.props.caveat)}
          timestamp={asStr(shot.props.timestamp)}
          accent={asStr(shot.props.accent)}
          compact={Boolean(shot.props.compact)}
        />
      );
    }

    case 'BENTO_GRID': {
      const statsRaw = asStr(shot.props.stats);
      const parsedItems = statsRaw
        ? statsRaw
            .split(';')
            .map((entry) => {
              const parts = entry.split(':').map((p) => p.trim());
              if (parts.length < 2) return null;
              return { label: parts[0], value: parts[1], note: parts[2] || '' };
            })
            .filter((x): x is { label: string; value: string; note: string } => x !== null)
        : undefined;
      return (
        <BentoStatGrid
          kicker={asStr(shot.props.kicker)}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          subtitle={asStr(shot.props.subtitle)}
          items={parsedItems && parsedItems.length > 0 ? parsedItems : undefined}
        />
      );
    }

    case 'RESOURCE_DROP': {
      const itemsRaw = asStr(shot.props.items);
      const parsedItems = itemsRaw ? itemsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      return (
        <ResourceDropCard
          badge={asStr(shot.props.badge)}
          title={asStr(shot.props.title) || asStr(shot.props.headline)}
          subtitle={asStr(shot.props.subtitle)}
          keyword={asStr(shot.props.keyword)}
          locationLabel={asStr(shot.props.locationLabel)}
          items={parsedItems}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'SAVINGS_RECEIPT': {
      const itemsRaw = asStr(shot.props.items);
      const parsedItems = itemsRaw
        ? itemsRaw
            .split(';')
            .map((entry) => {
              const parts = entry.split(':').map((p) => p.trim());
              if (parts.length < 2) return null;
              const monthlyPrice = Number(String(parts[1]).replace(/[^0-9.]/g, ''));
              if (!Number.isFinite(monthlyPrice)) return null;
              return {
                name: parts[0],
                monthlyPrice,
                category: parts[2] || undefined,
              };
            })
            .filter((x): x is { name: string; monthlyPrice: number; category: string | undefined } => x !== null)
        : undefined;
      return (
        <PricingSavingsReceipt
          kicker={asStr(shot.props.kicker)}
          title={asStr(shot.props.title) || asStr(shot.props.headline)}
          subtitle={asStr(shot.props.subtitle)}
          items={parsedItems && parsedItems.length > 0 ? parsedItems : undefined}
          freeStackTitle={asStr(shot.props.freeStackTitle)}
          freeStackSubtitle={asStr(shot.props.freeStackSubtitle)}
          freePriceLabel={asStr(shot.props.freePriceLabel)}
          savingsBadge={asStr(shot.props.savingsBadge)}
          theme={asStr(shot.props.theme) === 'dark' ? 'dark' : 'light'}
          accent={asStr(shot.props.accent)}
        />
      );
    }

    case 'PLATFORM_SAFE_ZONE': {
      return (
        <PlatformSafeZoneOverlay
          visible={shot.props.visible !== false}
          showLabels={shot.props.showLabels !== false}
          demoBackdrop={shot.props.demoBackdrop !== false}
        />
      );
    }

    case 'END_LOOP':
    case 'END_CREDITS': {
      const itemsRaw = asStr(shot.props.items);
      const items = itemsRaw ? itemsRaw.split(';').map((s) => s.trim()).filter(Boolean) : undefined;
      return (
        <EndLoop
          ctaMode={asStr(shot.props.ctaMode) || meta.ctaMode}
          headline={asStr(shot.props.headline) || asStr(shot.props.title)}
          subtext={asStr(shot.props.subtext)}
          items={items}
          seamlessLoopTransition={Boolean(meta.seamlessLoopTransition)}
        />
      );
    }

    case 'FACE':
    default:
      return <FullFaceShot shot={shot} meta={meta} bgColor={canvasBg} />;
  }
};

/**
 * Resolves visual Sequence windows accounting for optional J-Cut (audio leads, visual enters later)
 * and L-Cut (visual lingers after audio cut) offsets. Zero gap frames; 100% no-op when offsets are 0.
 */
function resolveShotVisualWindows(
  shots: ShotItem[],
  totalFrames: number,
): Array<{ shot: ShotItem; from: number; durationInFrames: number }> {
  if (shots.length === 0) return [];
  const boundaries: number[] = new Array(shots.length + 1);
  boundaries[0] = shots[0].startFrame;
  boundaries[shots.length] = totalFrames;

  for (let i = 1; i < shots.length; i++) {
    const prevShot = shots[i - 1];
    const nextShot = shots[i];
    const lCut = Math.max(0, Math.round(prevShot.lCutFrames ?? asNum(prevShot.props.lCutFrames, 0) ?? 0));
    const jCut = Math.max(0, Math.round(nextShot.jCutFrames ?? asNum(nextShot.props.jCutFrames, 0) ?? 0));
    const rawShift = Math.max(lCut, jCut);
    const maxSafeShift = Math.min(30, Math.floor(nextShot.durationFrames * 0.45));
    const shift = Math.min(rawShift, maxSafeShift);
    boundaries[i] = nextShot.startFrame + shift;
  }

  return shots.map((shot, i) => {
    const from = boundaries[i];
    const end = Math.max(from + 1, boundaries[i + 1]);
    return {
      shot,
      from,
      durationInFrames: end - from,
    };
  });
}

export const BasePresetComposition: React.FC<{
  timeline: TimelineData;
  styleOptions: PresetStyleOptions;
}> = ({ timeline, styleOptions }) => {
  useBundledFonts(Boolean(timeline.meta.media.hasBundledFontsCss));
  const visualWindows = resolveShotVisualWindows(timeline.shots, timeline.meta.totalFrames);

  return (
    <AbsoluteFill style={{ backgroundColor: styleOptions.canvasBg }}>
      <TwoZoneAudioMixer
        timeline={timeline}
        twoZoneLongForm={Boolean(styleOptions.twoZoneLongForm)}
        introEndSec={styleOptions.introEndSec ?? 35}
      />

      {visualWindows.map(({ shot, from, durationInFrames }) => (
        <Sequence key={shot.id} from={from} durationInFrames={durationInFrames}>
          <ShotDispatcher shot={shot} meta={timeline.meta} canvasBg={styleOptions.canvasBg} />
        </Sequence>
      ))}

      {timeline.meta.stakesBadge?.text && (
        <StakesBadge
          text={timeline.meta.stakesBadge.text}
          accent={timeline.meta.stakesBadge.accent}
        />
      )}

      {timeline.meta.hookOverlay?.text && (
        <HookContextOverlay
          text={timeline.meta.hookOverlay.text}
          kicker={timeline.meta.hookOverlay.kicker}
          durationSec={timeline.meta.hookOverlay.durationSec}
        />
      )}

      {styleOptions.showCaptions && timeline.captions.length > 0 && (
        <KineticCaptionPill captions={timeline.captions} />
      )}

      <ProgressBar color={styleOptions.progressColor} />

      <SafeZoneGuides enabled={Boolean(timeline.meta.showSafeZoneGuides)} />
    </AbsoluteFill>
  );
};
