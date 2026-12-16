import React from 'react';
import { Audio, Sequence, staticFile } from 'remotion';
import type { SfxCue, ShotItem, TimelineData } from '../core/types';

const DEFAULT_SHOT_SFX: Record<string, string> = {
  HIGHLIGHT_SWEEP: 'highlight',
  PROOF_CARD: 'pop',
  CAROUSEL: 'slide',
  CONTRARIAN_SPLIT: 'whoosh',
  RADIAL_ROADMAP: 'ding',
};

export function resolveShotSfxCues(timeline: TimelineData): SfxCue[] {
  const available = new Set(
    timeline.meta.media.sfxAvailable || ['pop', 'click', 'ding', 'whoosh', 'highlight', 'slide', 'tick'],
  );

  if (timeline.sfxCues && timeline.sfxCues.length > 0) {
    return timeline.sfxCues.filter((c) => available.has(c.sfx));
  }

  const derived: SfxCue[] = [];
  timeline.shots.forEach((shot: ShotItem, idx: number) => {
    const explicit = typeof shot.props.sfx === 'string' ? shot.props.sfx.toLowerCase().trim() : '';
    const sfxName = explicit || (idx > 0 ? DEFAULT_SHOT_SFX[shot.type] || '' : '');
    if (sfxName && available.has(sfxName)) {
      derived.push({
        id: `auto_${shot.id}_${sfxName}`,
        sfx: sfxName,
        frame: shot.startFrame,
        gain: 1.0,
        durationFrames: Math.round(timeline.meta.fps * 0.7),
        shotId: shot.id,
      });
    }
  });
  return derived;
}

export const SfxTrack: React.FC<{ timeline: TimelineData; maxFrame?: number }> = ({ timeline, maxFrame }) => {
  const cues = resolveShotSfxCues(timeline);
  const limit = maxFrame ?? timeline.meta.totalFrames;
  const baseVol = timeline.meta.volumes.sfx ?? 0.35;

  return (
    <>
      {cues
        .filter((c) => c.frame < limit)
        .map((cue) => (
          <Sequence
            key={cue.id}
            from={Math.max(0, cue.frame)}
            durationInFrames={Math.max(6, cue.durationFrames || Math.round(timeline.meta.fps * 0.7))}
          >
            <Audio src={staticFile(`sfx/${cue.sfx}.wav`)} volume={Math.min(0.85, baseVol * (cue.gain ?? 1.0))} />
          </Sequence>
        ))}
    </>
  );
};
