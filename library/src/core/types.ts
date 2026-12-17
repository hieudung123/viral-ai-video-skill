export type PresetId =
  | 'tool-replace'
  | 'workflow-walkthrough'
  | 'concept-simplifier'
  | 'contrarian-story'
  | 'rapid-tips'
  | 'deep-tutorial-16x9';

export type ShotType =
  | 'SPLIT'
  | 'FACE'
  | 'SCREEN'
  | 'HIGHLIGHT_SWEEP'
  | 'PROOF_CARD'
  | 'CAROUSEL'
  | 'CONCEPT_DIAGRAM'
  | 'CONTRARIAN_SPLIT'
  | 'RADIAL_ROADMAP'
  | 'PIP_SCREENCAST'
  | 'BEFORE_AFTER_WIPE'
  | 'NUMBER_COUNTER'
  | 'END_SCREEN_BINGE'
  | 'QUOTE_PROOF'
  | 'PROMPT_COPY'
  | 'SPLIT_COMPARISON'
  | 'CHAPTER_SLATE'
  | 'TIMER_COUNTDOWN'
  | 'CHECKLIST_RECEIPT'
  | 'NOTIFICATION_TOAST'
  | 'KEYCAP_SHORTCUT'
  | 'LIVE_BROWSER'
  | 'AUDIO_WAVEFORM'
  | 'SOURCE_CITATION'
  | 'BENTO_GRID'
  | 'RESOURCE_DROP'
  | 'SAVINGS_RECEIPT'
  | 'PLATFORM_SAFE_ZONE'
  | 'END_LOOP'
  | 'END_CREDITS';

export type CaptionZone = 'seam' | 'collision-lift' | 'host' | 'ui' | 'suppressed';

export interface ShotItem {
  id: string;
  index: number;
  beat: string;
  type: ShotType | string;
  props: Record<string, string | number | boolean>;
  narration: string;
  wordCount: number;
  startFrame: number;
  endFrame: number;
  durationFrames: number;
  startSec: number;
  endSec: number;
  captionZone: CaptionZone;
  jCutFrames?: number;
  lCutFrames?: number;
}

export interface CaptionCue {
  text: string;
  startFrame: number;
  endFrame: number;
  zone: CaptionZone;
  shotId: string;
}

export interface SfxCue {
  id: string;
  sfx: string;
  frame: number;
  gain?: number;
  durationFrames?: number;
  shotId?: string;
  label?: string;
}

export interface PunchInMarker {
  frame: number;
  timeSec: number;
  pauseMs: number;
  triggerType: string;
  zoom: string;
  cueText: string;
}

export interface DeadAirTrim {
  startFrame: number;
  endFrame: number;
  startSec: number;
  endSec: number;
  durationMs: number;
  action: string;
  targetMs: number;
  reason: string;
}

export interface HookOverlayMeta {
  text: string;
  kicker?: string;
  durationSec?: number;
}

export interface StakesBadgeMeta {
  text: string;
  accent?: string;
}

export interface TimelineMeta {
  title: string;
  theme: 'light-editorial' | 'pure-white' | 'dark-editorial' | string;
  preset: PresetId | string;
  width: number;
  height: number;
  fps: number;
  totalFrames: number;
  durationSec: number;
  voiceStartFrame: number;
  bgmStartFrame: number;
  voiceDurationSec: number | null;
  totalWords: number;
  effectiveWpm: number;
  totalCuts: number;
  cutsPer10s: number;
  cutsFirst5s: number;
  minShotSec: number;
  medianShotSec: number;
  sub1sCuts: number;
  beatSharesPct: Record<string, number>;
  ctaMode: string;
  timingSource: 'audio_timing.json' | 'wpm_proportional';
  captionSource: 'captions.srt' | 'auto_chunks' | 'none';
  faceObjectPosition?: {
    split?: string;
    full?: string;
    cta?: string;
  };
  volumes: {
    voice: number;
    bgm: number;
    sfx: number;
  };
  punchInMarkers?: PunchInMarker[];
  deadAirTrims?: DeadAirTrim[];
  hookOverlay?: HookOverlayMeta;
  stakesBadge?: StakesBadgeMeta;
  showSafeZoneGuides?: boolean;
  seamlessLoopTransition?: boolean;
  media: {
    voice: string | null;
    bgm: string | null;
    face: string | null;
    screen: string | null;
    faceFile?: string | null;
    screenFile?: string | null;
    available: Record<string, string>;
    durationsSec?: Record<string, number>;
    blurBackdrops?: Record<string, string>;
    sfxAvailable?: string[];
    hasBundledFontsCss?: boolean;
  };
}

export interface TimelineData {
  meta: TimelineMeta;
  shots: ShotItem[];
  captions: CaptionCue[];
  sfxCues?: SfxCue[];
}
