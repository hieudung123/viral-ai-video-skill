import React from 'react';
import { Composition } from 'remotion';
import type { TimelineData } from './core';
import timelineJson from './generated/timeline.json';
import timelineLongJson from './generated/timeline_long.json';
import {
  ConceptSimplifierPreset,
  ContrarianStoryPreset,
  DeepTutorial16x9Preset,
  RapidTipsPreset,
  ShowcaseReel,
  ShowcaseReel16x9,
  ToolReplacePreset,
  WorkflowWalkthroughPreset,
} from './presets';

const timeline = timelineJson as unknown as TimelineData;
const timelineLong = timelineLongJson as unknown as TimelineData;

function resolvePresetComponent(preset: string): React.FC<{ timeline: TimelineData }> {
  switch (preset.toLowerCase()) {
    case 'workflow-walkthrough':
      return WorkflowWalkthroughPreset;
    case 'concept-simplifier':
      return ConceptSimplifierPreset;
    case 'contrarian-story':
      return ContrarianStoryPreset;
    case 'rapid-tips':
      return RapidTipsPreset;
    case 'deep-tutorial-16x9':
      return DeepTutorial16x9Preset;
    case 'tool-replace':
    default:
      return ToolReplacePreset;
  }
}

export const RemotionRoot: React.FC = () => {
  const ActivePreset = resolvePresetComponent(String(timeline.meta.preset || 'tool-replace'));

  return (
    <>
      <Composition
        id="ViralVideo"
        component={ActivePreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={timeline.meta.width}
        height={timeline.meta.height}
        defaultProps={{ timeline }}
      />

      <Composition
        id="ToolReplace"
        component={ToolReplacePreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={1080}
        height={1920}
        defaultProps={{ timeline }}
      />

      <Composition
        id="WorkflowWalkthrough"
        component={WorkflowWalkthroughPreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={1080}
        height={1920}
        defaultProps={{ timeline }}
      />

      <Composition
        id="ConceptSimplifier"
        component={ConceptSimplifierPreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={1080}
        height={1920}
        defaultProps={{ timeline }}
      />

      <Composition
        id="ContrarianStory"
        component={ContrarianStoryPreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={1080}
        height={1920}
        defaultProps={{ timeline }}
      />

      <Composition
        id="RapidTips"
        component={RapidTipsPreset}
        durationInFrames={timeline.meta.totalFrames}
        fps={timeline.meta.fps}
        width={1080}
        height={1920}
        defaultProps={{ timeline }}
      />

      <Composition
        id="DeepTutorial16x9"
        component={DeepTutorial16x9Preset}
        durationInFrames={timelineLong.meta.totalFrames}
        fps={timelineLong.meta.fps}
        width={1920}
        height={1080}
        defaultProps={{ timeline: timelineLong }}
      />

      <Composition
        id="ShowcaseReel"
        component={ShowcaseReel}
        durationInFrames={420}
        fps={30}
        width={1080}
        height={1920}
      />

      <Composition
        id="ShowcaseReel16x9"
        component={ShowcaseReel16x9}
        durationInFrames={330}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
